import reflex as rx
from typing import List, Dict, Any
from ..state import AppState
from ..components.analytics import AnalyticsState, analytics_main

class ResponsesState(AppState):
    # Response management
    current_responses: List[Dict[str, Any]] = []
    responses_loading: bool = False
    selected_response: Dict[str, Any] = {}
    
    def load_responses(self):
        """Load responses for current survey"""
        if not self.current_survey_id:
            return
        
        try:
            self.responses_loading = True
            # Use direct function calls instead of HTTP requests to avoid deadlocks
            from surveychat_app.db.session import get_db
            from surveychat_app.services import response_service
            
            # Get database session
            db = next(get_db())
            
            try:
                # Get responses for current survey
                responses = response_service.get_survey_responses(db, self.current_survey_id)
                self.current_responses = [
                    {
                        "id": str(r.id),
                        "survey_id": str(r.survey_id),
                        "responses": r.responses,
                        "respondent_name": r.respondent_name,
                        "respondent_email": r.respondent_email,
                        "submitted_at": r.submitted_at.isoformat() if r.submitted_at else "",
                        "status": "completed"
                    }
                    for r in responses
                ]
                self.log_debug(f"Loaded {len(self.current_responses)} responses via direct calls")
                
                # Also load analytics data
                from surveychat_app.components.analytics import AnalyticsState
                analytics_state = AnalyticsState()
                analytics_state.load_survey_analytics(self.current_survey_id)
            finally:
                db.close()
                
        except Exception as e:
            self.log_debug(f"Error loading responses via direct calls: {str(e)}")
        finally:
            self.responses_loading = False
    
    def view_response_details(self, response_id: str):
        """View detailed response"""
        for response in self.current_responses:
            if response["id"] == response_id:
                self.selected_response = response
                break
        self.log_debug(f"Viewing response: {response_id}")
    
    def export_responses_csv(self):
        """Export responses to CSV format"""
        try:
            self.log_info("CSV export initiated for responses")
            
            if not self.current_responses:
                self.set_status_message("No responses to export")
                return False
            
            # Prepare CSV data structure
            csv_data = []
            
            # Get current survey details
            survey_title = self.current_survey.title if self.current_survey.title else "Survey"
            
            # Process each response
            for response in self.current_responses:
                csv_row = {
                    "response_id": response.get("id", ""),
                    "survey_title": survey_title,
                    "respondent_name": response.get("respondent_name", "Anonymous"),
                    "respondent_email": response.get("respondent_email", ""),
                    "submitted_at": response.get("submitted_at", ""),
                    "completion_status": response.get("status", "completed"),
                }
                
                # Add individual question responses
                if "answers" in response:
                    for i, answer in enumerate(response["answers"]):
                        question_key = f"question_{i+1}"
                        answer_key = f"answer_{i+1}"
                        csv_row[question_key] = answer.get("question_text", f"Question {i+1}")
                        csv_row[answer_key] = answer.get("answer_text", "")
                
                csv_data.append(csv_row)
            
            # Generate filename with timestamp
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"survey_responses_{survey_title.replace(' ', '_')}_{timestamp}.csv"
            
            # Trigger download (using state method to handle file download)
            self.download_data(csv_data, filename)
            self.set_status_message(f"CSV export completed: {len(csv_data)} responses exported")
            self.log_info(f"CSV export completed successfully: {filename}")
            
            return True
            
        except Exception as e:
            error_msg = f"Error exporting CSV: {str(e)}"
            self.log_error(error_msg)
            self.set_status_message(error_msg)
            return False

def responses_header() -> rx.Component:
    """Responses page header"""
    return rx.vstack(
        rx.hstack(
            rx.vstack(
                rx.heading("Survey Responses", size="7"),
                rx.text(f"Viewing responses for: {AppState.current_survey.title}", color="gray.600"),
                spacing="2",
                align="start"
            ),
            rx.spacer(),
            rx.hstack(
                rx.button(
                    rx.icon("refresh-cw", size=16),
                    "Refresh",
                    on_click=ResponsesState.load_responses,
                    variant="outline"
                ),
                rx.button(
                    rx.icon("download", size=16),
                    "Export CSV",
                    on_click=lambda: ResponsesState.export_responses_csv(),
                    color_scheme="green",
                    variant="outline"
                ),
                spacing="3"
            ),
            width="100%",
            align="center"
        ),
        spacing="4",
        width="100%",
        padding_bottom="6"
    )

def response_summary_cards() -> rx.Component:
    """Summary cards showing key metrics"""
    return rx.grid(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.icon("users", size=20, color="blue.500"),
                    rx.text("Total Responses", font_weight="600"),
                    width="100%",
                    justify="between"
                ),
                rx.text(
                    ResponsesState.current_responses.length(),
                    font_size="2xl",
                    font_weight="700",
                    color="blue.600"
                ),
                spacing="2",
                align="start",
                width="100%"
            ),
            bg="white",
            border_radius="lg",
            border="1px solid",
            border_color="gray.200",
            padding="4",
            min_height="100px"
        ),
        
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.icon("clock", size=20, color="green.500"),
                    rx.text("Latest Response", font_weight="600"),
                    width="100%",
                    justify="between"
                ),
                rx.text(
                    rx.cond(
                        ResponsesState.current_responses.length() > 0,
                        ResponsesState.current_responses[0]["submitted_at"].to(str)[:16].replace("T", " "),
                        "No responses"
                    ),
                    font_size="lg",
                    font_weight="600",
                    color="green.600"
                ),
                spacing="2",
                align="start",
                width="100%"
            ),
            bg="white",
            border_radius="lg",
            border="1px solid",
            border_color="gray.200",
            padding="4",
            min_height="100px"
        ),
        
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.icon("trending-up", size=20, color="purple.500"),
                    rx.text("Completion Rate", font_weight="600"),
                    width="100%",
                    justify="between"
                ),
                rx.text(
                    "100%",
                    font_size="2xl",
                    font_weight="700",
                    color="purple.600"
                ),
                spacing="2",
                align="start",
                width="100%"
            ),
            bg="white",
            border_radius="lg",
            border="1px solid",
            border_color="gray.200",
            padding="4",
            min_height="100px"
        ),
        
        columns="3",
        spacing="4",
        width="100%"
    )

def responses_table() -> rx.Component:
    """Table showing all responses"""
    return rx.box(
        rx.vstack(
            rx.heading("Response Details", size="5"),
            
            rx.cond(
                ResponsesState.responses_loading,
                rx.center(
                    rx.vstack(
                        rx.spinner(size="3"),
                        rx.text("Loading responses...", color="gray.600"),
                        spacing="3"
                    ),
                    height="200px"
                ),
                
                rx.cond(
                    ResponsesState.current_responses.length() > 0,
                    rx.scroll_area(
                        rx.table.root(
                            rx.table.header(
                                rx.table.row(
                                    rx.table.column_header_cell("Respondent"),
                                    rx.table.column_header_cell("Email"),
                                    rx.table.column_header_cell("Submitted"),
                                    rx.table.column_header_cell("Actions"),
                                )
                            ),
                            rx.table.body(
                                rx.foreach(
                                    ResponsesState.current_responses,
                                    lambda response: rx.table.row(
                                        rx.table.cell(
                                            rx.cond(response["respondent_name"], response["respondent_name"], "Anonymous"),
                                            font_weight="500"
                                        ),
                                        rx.table.cell(
                                            rx.cond(response["respondent_email"], response["respondent_email"], "—"),
                                            color="gray.600"
                                        ),
                                        rx.table.cell(
                                            response["submitted_at"].to(str)[:16].replace("T", " "),
                                            color="gray.600"
                                        ),
                                        rx.table.cell(
                                            rx.button(
                                                rx.icon("eye", size=14),
                                                "View",
                                                on_click=lambda r=response: ResponsesState.view_response_details(r["id"]),
                                                size="1",
                                                variant="ghost"
                                            )
                                        )
                                    )
                                )
                            ),
                            width="100%"
                        ),
                        height="400px",
                        scrollbars="vertical"
                    ),
                    
                    rx.center(
                        rx.vstack(
                            rx.icon("inbox", size=64, color="gray.300"),
                            rx.text("No responses yet", font_size="lg", color="gray.500"),
                            rx.text("Share your survey to start collecting responses", color="gray.400"),
                            spacing="3",
                            align="center"
                        ),
                        height="200px"
                    )
                )
            ),
            
            spacing="4",
            align="start",
            width="100%"
        ),
        bg="white",
        border_radius="lg",
        border="1px solid",
        border_color="gray.200",
        padding="6",
        width="100%"
    )

@rx.page(route="/responses", on_load=ResponsesState.load_responses)
def responses() -> rx.Component:
    """Survey responses page with analytics"""
    return rx.vstack(
        responses_header(),
        response_summary_cards(),
        
        rx.tabs.root(
            rx.tabs.list(
                rx.tabs.trigger("Response Data", value="data"),
                rx.tabs.trigger("Analytics", value="analytics"),
                rx.tabs.trigger("AI Insights", value="insights"),
            ),
            
            rx.tabs.content(
                responses_table(),
                value="data"
            ),
            
            rx.tabs.content(
                analytics_main(),
                value="analytics"
            ),
            
            rx.tabs.content(
                rx.center(
                    rx.vstack(
                        rx.icon("brain", size=64, color="purple.300"),
                        rx.text("AI Insights Coming Soon", font_size="lg", color="gray.500"),
                        rx.text("Advanced AI analysis of your survey responses", color="gray.400"),
                        spacing="3",
                        align="center"
                    ),
                    height="400px"
                ),
                value="insights"
            ),
            
            default_value="data",
            width="100%"
        ),
        
        spacing="6",
        width="100%"
    ) 