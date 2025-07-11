"""Pydantic schemas for analytics API responses."""

import datetime
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, ConfigDict


class SurveyAnalyticsOverview(BaseModel):
    """Schema for survey analytics overview."""

    survey_id: str
    survey_title: str
    total_responses: int
    total_questions: int
    completion_rate: float
    recent_responses: int
    avg_responses_per_day: float
    survey_status: str
    created_at: Optional[str] = None
    last_response_at: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class ResponseTrend(BaseModel):
    """Schema for response trend data point."""

    date: str
    responses: int
    cumulative: int

    model_config = ConfigDict(from_attributes=True)


class QuestionStats(BaseModel):
    """Schema for question statistics."""

    response_count: int
    response_rate: float
    answer_distribution: Dict[str, int]
    total_answers: int
    average_rating: Optional[float] = None
    min_rating: Optional[float] = None
    max_rating: Optional[float] = None
    average_value: Optional[float] = None
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    most_common_answer: Optional[str] = None
    answer_options: Optional[List[str]] = None

    model_config = ConfigDict(from_attributes=True)


class QuestionAnalytics(BaseModel):
    """Schema for question analytics."""

    question_text: str
    question_type: str
    stats: QuestionStats

    model_config = ConfigDict(from_attributes=True)


class QuestionAnalyticsResponse(BaseModel):
    """Schema for question analytics response."""

    total_responses: int
    questions: Dict[str, QuestionAnalytics]

    model_config = ConfigDict(from_attributes=True)


class DeviceTypes(BaseModel):
    """Schema for device type distribution."""

    desktop: int
    mobile: int
    tablet: int
    unknown: int

    model_config = ConfigDict(from_attributes=True)


class DemographicAnalytics(BaseModel):
    """Schema for demographic analytics."""

    total_responses: int
    respondents_with_names: int
    respondents_with_emails: int
    unique_ip_addresses: int
    device_types: DeviceTypes
    completion_times: List[float]
    response_rate_by_day: Dict[str, int]
    geographic_distribution: Dict[str, int]

    model_config = ConfigDict(from_attributes=True)


class SurveyAnalyticsSummary(BaseModel):
    """Schema for survey analytics summary."""

    survey_id: str
    title: str
    status: str
    is_published: bool
    total_responses: int
    recent_responses: int
    created_at: Optional[str] = None
    updated_at: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class UserSurveysAnalytics(BaseModel):
    """Schema for user surveys analytics."""

    total_surveys: int
    total_responses: int
    active_surveys: int
    published_surveys: int
    average_responses_per_survey: float
    surveys: List[SurveyAnalyticsSummary]

    model_config = ConfigDict(from_attributes=True)


class AnalyticsExportRequest(BaseModel):
    """Schema for analytics export request."""

    survey_id: str
    export_type: str = "overview"  # overview, trends, questions, demographics
    date_from: Optional[str] = None
    date_to: Optional[str] = None
    format: str = "json"  # json, csv, pdf

    model_config = ConfigDict(from_attributes=True)


class AnalyticsExportResponse(BaseModel):
    """Schema for analytics export response."""

    export_id: str
    survey_id: str
    export_type: str
    format: str
    download_url: Optional[str] = None
    status: str = "processing"  # processing, completed, failed
    created_at: datetime.datetime

    model_config = ConfigDict(from_attributes=True)
