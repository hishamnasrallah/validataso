import reflex as rx
from typing import List, Dict, Any
from ..state import AppState
from ..components.analytics import AnalyticsState, analytics_main
from surveychat_app.components.design_system import Button, Input, Alert, Badge, Loading, Avatar
import logging
logger = logging.getLogger(__name__)

class ResponsesState(AppState):
    # Response management
    current_responses: List[Dict[str, Any]] = []
    responses_loading: bool = False
    selected_response: Dict[str, Any] = {}
    
    def load_responses(self):
        """Load responses for current survey"""
        logger.info(f"Loading responses for survey: {self.current_survey_id}")
        if not self.current_survey_id:
            logger.warning("No current survey ID")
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
                logger.info(f"Loaded {self.current_responses.length() if hasattr(self.current_responses, 'length') else len(self.current_responses)} responses")
                
                # Also load analytics data
                from surveychat_app.components.analytics import AnalyticsState
                analytics_state = AnalyticsState()
                analytics_state.load_survey_analytics(self.current_survey_id)
            finally:
                db.close()
                
        except Exception as e:
            logger.error(f"Error loading responses: {str(e)}")
        finally:
            self.responses_loading = False
    
    def view_response_details(self, response_id: str):
        """View detailed response"""
        logger.info(f"Viewing response details: {response_id}")
        for response in self.current_responses:
            if response["id"] == response_id:
                self.selected_response = response
                break
    
    def export_responses_csv(self):
        """Export responses to CSV format"""
        logger.info("Exporting responses to CSV")
        try:
            if not self.current_responses:
                logger.warning("No responses to export")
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
            logger.info(f"CSV export completed successfully: {filename}")
            
            return True
            
        except Exception as e:
            error_msg = f"Error exporting CSV: {str(e)}"
            logger.error(error_msg)
            self.set_status_message(error_msg)
            return False

def safe_get(response, key, default):
    try:
        return response[key]
    except (KeyError, AttributeError, TypeError):
        return default

def responses_header() -> rx.Component:
    """Responses page header"""
    logger.info("Rendering responses header")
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
                Button(
                    "Refresh",
                    left_icon=rx.icon("refresh-cw", size=16),
                                            on_click=ResponsesState.load_responses,
                    variant="outline"
                ),
                Button(
                    "Export CSV",
                    left_icon=rx.icon("download", size=16),
                                            on_click=ResponsesState.export_responses_csv,
                    variant="outline",
                    color_scheme="green"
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
    logger.info("Rendering response summary cards")
    responses_list = ResponsesState.current_responses.to(list)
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
                    ResponsesState.current_responses.length() if hasattr(ResponsesState.current_responses, 'length') else len(ResponsesState.current_responses),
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
                        ResponsesState.current_responses.length() > 0 if hasattr(ResponsesState.current_responses, 'length') else len(ResponsesState.current_responses) > 0,
                        "Recent",  # Simplified for now to avoid complex Var operations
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
                    rx.icon("check-circle", size=20, color="purple.500"),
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
    """Responses data table"""
    logger.info("Rendering responses table")
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text("Response Details", font_weight="600", font_size="lg"),
                rx.spacer(),
                rx.cond(
                    ResponsesState.responses_loading,
                    Loading(),
                    rx.fragment()
                ),
                width="100%"
            ),
            rx.cond(
                ResponsesState.current_responses.length() == 0 if hasattr(ResponsesState.current_responses, 'length') else len(ResponsesState.current_responses) == 0,
                rx.center(
                    rx.vstack(
                        rx.icon("inbox", size=48, color="gray.400"),
                        rx.text("No responses yet", font_size="lg", color="gray.600"),
                        rx.text("Responses will appear here once people start taking your survey", color="gray.500"),
                        spacing="3"
                    ),
                    padding="8"
                ),
                rx.box(
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell("Respondent"),
                                rx.table.column_header_cell("Submitted"),
                                rx.table.column_header_cell("Status"),
                                rx.table.column_header_cell("Actions"),
                            ),
                        ),
                        rx.table.body(
                            rx.foreach(
                                ResponsesState.current_responses.to(list),
                                lambda response: rx.table.row(
                                    rx.table.cell(
                                        rx.hstack(
                                            Avatar(
                                                name=safe_get(response, "respondent_name", "Anonymous")[:2].upper(),
                                                size="sm"
                                            ),
                                            rx.vstack(
                                                rx.text(safe_get(response, "respondent_name", "Anonymous"), font_weight="600"),
                                                rx.text(safe_get(response, "respondent_email", ""), font_size="sm", color="gray.600"),
                                                spacing="1",
                                                align="start"
                                            ),
                                            spacing="3"
                                        )
                                    ),
                                    rx.table.cell(
                                        rx.text(
                                            response.to(dict)["submitted_at"].to(str)[:16].replace("T", " ") if safe_get(response, "submitted_at", None) else "N/A",
                                            font_size="sm"
                                        )
                                    ),
                                    rx.table.cell(
                                        Badge(
                                            safe_get(response, "status", "completed"),
                                            color="green",
                                            variant="flat"
                                        )
                                    ),
                                    rx.table.cell(
                                        Button(
                                            "View",
                                            size="sm",
                                            variant="outline",
                                            on_click=lambda rid=safe_get(response, "id", ""): ResponsesState.view_response_details(rid)
                                        )
                                    )
                                )
                            )
                        ),
                        variant="surface",
                        width="100%",
                    )
                )
            ),
            spacing="4",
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
    """Responses page"""
    logger.info("Rendering responses page")
    return rx.container(
        rx.vstack(
            responses_header(),
            response_summary_cards(),
            responses_table(),
            spacing="6",
            width="100%"
        ),
        max_width="1200px",
        padding="6"
    )

responses_page = responses

def placeholder_responses():
    return None 