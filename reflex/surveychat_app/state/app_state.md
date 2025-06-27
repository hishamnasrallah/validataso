class AppState(_StateBase):
    def _trigger_ui_refresh(self) -> None:
    def _mark_background_processing_start(self) -> None:
    def _mark_background_processing_complete(self) -> None:
    def on_load(self) -> None:
    def _ensure_questions_have_conditions(self) -> None:
    def _make_api_request(
    def login(self, form_data: dict):
    def register(self, form_data: dict):
    def logout(self):
    def google_login(self):
    def start_oauth_polling(self):
    def handle_google_callback(self, code: str, state: str):
    def complete_google_login(self, user_info: dict, google_tokens: dict):
    def check_google_oauth_status(self):
    def cancel_google_oauth(self):
    def simulate_google_callback(self, test_email: str = "test@example.com"):
    def get_auth_headers(self) -> Dict[str, str]:
    def add_question(
    def update_question(self, index: int, text: str, qtype: str):
    def update_question_text(self, index: int, text: str):
    def update_question_type(self, index: int, qtype: str):
    def update_question_description(self, index: int, description: str):
    def update_question_required(self, index: int, required: bool):
    def update_question_min_value(self, index: int, min_val: int):
    def update_question_max_value(self, index: int, max_val: int):
    def handle_number_input(self, index: int, value_str: str, field: str):
    def add_question_option(self, question_index: int, option_text: str):
    def delete_question(self, index: int):
    def reset_survey(self):
    def generate_questions(self, topic: str) -> List[SurveyQuestion]:
    def _create_question_generation_prompt(self, topic: str) -> str:
    def _clean_ai_response_for_json(self, response: str) -> str:
    def _parse_ai_questions_response(self, ai_response: str, topic: str) -> List[SurveyQuestion]:
    def _parse_natural_language_questions(self, response: str, topic: str) -> List[SurveyQuestion]:
    def _set_survey_metadata(self, topic: str):
    def _create_fallback_questions(self, topic: str) -> List[SurveyQuestion]:
    def quick_start_customer_feedback(self):
    def quick_start_employee_survey(self):
    def log_debug(self, message: str, data: Optional[Dict] = None):
    def log_info(self, message: str, data: Optional[Dict] = None):
    def log_error(self, message: str, data: Optional[Dict] = None):
    def log_warning(self, message: str, data: Optional[Dict] = None):
    def set_status_message(self, message: str):
    def clear_debug_logs(self):
    def toggle_debug(self):
    def debug_execution_context(self):
    def navigate_to(self, page: str):
    def toggle_sidebar(self):
    def collapse_sidebar(self):
    def expand_sidebar(self):
    def set_view_mode(self, mode: str):
    def set_mobile_view(self, view: str):
    def toggle_share_section(self):
    def set_survey_tab(self, tab: str):
    def toggle_thinking_expanded(self, thinking_id: str):
    def update_user_settings(self, **kwargs):
    def load_saved_surveys(self):
    def load_response_data(self, survey_id: str):
    def show_current_survey_questions_in_chat(self):
    def edit_survey(self, survey_id: str):
    def duplicate_survey(self, survey_id: str):
    def delete_survey(self, survey_id: str):
    def view_survey_responses(self, survey_id: str):
    def view_response_details(self, response_id: str):
    def select_survey_by_title(self, title: str):
    def save_current_survey(self):
    def publish_survey(self):
    def unpublish_survey(self):
    def copy_to_clipboard(self, text: str):
    def set_theme_preference(self, theme: str):
    def set_accent_color(self, color: str):
    def set_compact_mode(self, enabled: bool):
    def set_auto_save_enabled(self, enabled: bool):
    def set_save_chat_history(self, enabled: bool):
    def set_default_survey_type(self, survey_type: str):
    def set_email_notifications(self, enabled: bool):
    def set_response_alerts(self, enabled: bool):
    def set_weekly_summary(self, enabled: bool):
    def set_user_display_name(self, name: str):
    def set_language_preference(self, language: str):
    def set_data_sharing_enabled(self, enabled: bool):
    def set_analytics_enabled(self, enabled: bool):
    def set_export_format(self, format: str):
    def set_backup_frequency(self, frequency: str):
    def enable_profile_edit(self):
    def cancel_profile_edit(self):
    def add_routing_condition(self, question_index: int):
    def delete_routing_condition(self, question_index: int, condition_index: int):
    def update_routing_condition_trigger(
    def update_routing_condition_action(
    def update_routing_condition_target(
    def update_routing_condition_end_message(
    def update_routing_condition_count_limit(
    def get_available_question_targets(self, current_question_index: int) -> List[str]:
    def start_survey(self):
    def next_question(self):
    def previous_question(self):
    def go_to_question(self, question_number: int):
    def get_current_question(self) -> SurveyQuestion | None:
    def set_answer(self, answer: Any):
    def get_answer(self) -> Any:
    def clear_answer(self):
    def is_question_answered(self, question_id: str) -> bool:
    def is_current_question_answered(self) -> bool:
    def complete_survey(self):
    def restart_survey(self):
    def reset_survey_state(self):
    def save_survey_results(self):
    def evaluate_question_conditions(self) -> Optional[Dict[str, Any]]:
    def _condition_matches(self, condition: Dict[str, Any], answer: Any) -> bool:
    def apply_conditional_navigation(self) -> bool:
    def _find_question_index_by_id(self, question_id: str) -> int:
    def _get_answer_count_for_value(self, answer_value: str) -> int:
    def next_question_with_routing(self):
    def validate_routing_logic(self) -> List[str]:
    def get_approval_status(self, question_id: str) -> str:
    def approve_question(self, question_id: str):
    def reject_question(self, question_id: str):
    def approve_all_questions(self):
    def reject_all_questions(self):
    def remove_rejected_questions(self):
    def handle_keyup(self, key: str):
    def handle_chat_submit(self):
    def handle_chat_clear(self):
    def _process_ai_response_sync(self, message: str):
    def _process_ai_response_async(self, message: str):
    def call_ai_service(self, message: str) -> str:
    def _call_ollama(self, message: str) -> str:
    def start_streaming(self):
    def append_stream_content(self, content: str):
    def end_streaming(self):
    def _call_openai(self, message: str) -> str:
    def _call_anthropic(self, message: str) -> str:
    def _is_survey_generation_request(self, message: str) -> bool:
    def _extract_survey_topic(self, message: str) -> str:
    def _call_custom_api(self, message: str) -> str:
    def _get_error_message(self, error_str: str) -> str:
    def toggle_model_selector(self):
    def set_ai_provider(self, provider: str):
    def set_ai_model(self, model: str):
    def set_model(self, model: str):
    def toggle_use_own_api_key(self):
    def set_use_own_api_key(self, value: bool):
    def export_user_data(self):
    def clear_cache(self):
    def reset_settings(self):
    def confirm_delete_account(self):
    def delete_account_confirmed(self):
    def save_all_settings(self):
    def save_profile_changes(self):
    def set_survey_title(self, title: str):
    def set_survey_description(self, description: str):
    def set_survey_welcome_title(self, welcome_title: str):
    def set_survey_welcome_message(self, welcome_message: str):
    def set_survey_thank_you_message(self, thank_you_message: str):
    def _parse_and_process_ai_response(self, ai_response: str, user_input: str):
    def _contains_survey_questions(self, response: str) -> bool:
    def _contains_natural_language_questions(self, response: str) -> bool:
    def _extract_thinking_content(self, ai_response: str) -> str:
    def approve_question(self, question_id: str):
    def add_message(
    def set_current_message(self, message: str):
    def add_questions_to_chat(self, questions: SurveyQuestion | None):
