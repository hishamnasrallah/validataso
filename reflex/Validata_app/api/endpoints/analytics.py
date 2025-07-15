"""Analytics API endpoints for survey analytics and reporting."""

import logging
import uuid
import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from Validata_app.api.dependencies import get_current_user
from Validata_app.db.session import get_db
from Validata_app.models.user import User as UserModel
from Validata_app.schemas import analytics as analytics_schema
from Validata_app.services import analytics_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get(
    "/surveys/{survey_id}/analytics/overview",
    response_model=analytics_schema.SurveyAnalyticsOverview,
    status_code=status.HTTP_200_OK,
)
def get_survey_analytics_overview(
    survey_id: str,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Get comprehensive analytics overview for a survey."""
    try:
        logger.info(f"Getting analytics overview for survey {survey_id} by user {current_user.id}")

        analytics = analytics_service.get_survey_analytics_overview(
            db=db, survey_id=survey_id, user_id=str(current_user.id)
        )

        if not analytics:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Survey not found or access denied"
            )

        return analytics_schema.SurveyAnalyticsOverview(**analytics)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting survey analytics overview: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.get(
    "/surveys/{survey_id}/analytics/trends",
    response_model=List[analytics_schema.ResponseTrend],
    status_code=status.HTTP_200_OK,
)
def get_survey_response_trends(
    survey_id: str,
    days: int = Query(30, ge=1, le=365, description="Number of days to analyze"),
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Get response trends over time for a survey."""
    try:
        logger.info(f"Getting response trends for survey {survey_id} over {days} days")

        trends = analytics_service.get_response_trends(
            db=db, survey_id=survey_id, user_id=str(current_user.id), days=days
        )

        if not trends:
            # Return empty list if no data or access denied
            return []

        return [analytics_schema.ResponseTrend(**trend) for trend in trends]

    except Exception as e:
        logger.error(f"Error getting response trends: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.get(
    "/surveys/{survey_id}/analytics/questions",
    response_model=analytics_schema.QuestionAnalyticsResponse,
    status_code=status.HTTP_200_OK,
)
def get_survey_question_analytics(
    survey_id: str,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Get detailed analytics for each question in a survey."""
    try:
        logger.info(f"Getting question analytics for survey {survey_id}")

        analytics = analytics_service.get_question_analytics(
            db=db, survey_id=survey_id, user_id=str(current_user.id)
        )

        if not analytics:
            # Return empty response if no data or access denied
            return analytics_schema.QuestionAnalyticsResponse(total_responses=0, questions={})

        # Convert the nested structure to proper schema objects
        questions = {}
        for question_id, question_data in analytics.get("questions", {}).items():
            stats_data = question_data.get("stats", {})
            stats = analytics_schema.QuestionStats(**stats_data)
            questions[question_id] = analytics_schema.QuestionAnalytics(
                question_text=question_data.get("question_text", ""),
                question_type=question_data.get("question_type", ""),
                stats=stats,
            )

        return analytics_schema.QuestionAnalyticsResponse(
            total_responses=analytics.get("total_responses", 0), questions=questions
        )

    except Exception as e:
        logger.error(f"Error getting question analytics: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.get(
    "/surveys/{survey_id}/analytics/demographics",
    response_model=analytics_schema.DemographicAnalytics,
    status_code=status.HTTP_200_OK,
)
def get_survey_demographic_analytics(
    survey_id: str,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Get demographic analytics for survey responses."""
    try:
        logger.info(f"Getting demographic analytics for survey {survey_id}")

        analytics = analytics_service.get_demographic_analytics(
            db=db, survey_id=survey_id, user_id=str(current_user.id)
        )

        if not analytics:
            # Return empty response if no data or access denied
            return analytics_schema.DemographicAnalytics(
                total_responses=0,
                respondents_with_names=0,
                respondents_with_emails=0,
                unique_ip_addresses=0,
                device_types=analytics_schema.DeviceTypes(desktop=0, mobile=0, tablet=0, unknown=0),
                completion_times=[],
                response_rate_by_day={},
                geographic_distribution={},
            )

        # Convert device_types to proper schema
        device_types = analytics_schema.DeviceTypes(**analytics.get("device_types", {}))

        return analytics_schema.DemographicAnalytics(
            total_responses=analytics.get("total_responses", 0),
            respondents_with_names=analytics.get("respondents_with_names", 0),
            respondents_with_emails=analytics.get("respondents_with_emails", 0),
            unique_ip_addresses=analytics.get("unique_ip_addresses", 0),
            device_types=device_types,
            completion_times=analytics.get("completion_times", []),
            response_rate_by_day=analytics.get("response_rate_by_day", {}),
            geographic_distribution=analytics.get("geographic_distribution", {}),
        )

    except Exception as e:
        logger.error(f"Error getting demographic analytics: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.get(
    "/analytics/user/surveys",
    response_model=analytics_schema.UserSurveysAnalytics,
    status_code=status.HTTP_200_OK,
)
def get_user_surveys_analytics(
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Get analytics overview for all surveys owned by the current user."""
    try:
        logger.info(f"Getting user surveys analytics for user {current_user.id}")

        analytics = analytics_service.get_user_surveys_analytics(
            db=db, user_id=str(current_user.id)
        )

        if not analytics:
            # Return empty response if no data
            return analytics_schema.UserSurveysAnalytics(
                total_surveys=0,
                total_responses=0,
                active_surveys=0,
                published_surveys=0,
                average_responses_per_survey=0.0,
                surveys=[],
            )

        # Convert surveys to proper schema objects
        surveys = []
        for survey_data in analytics.get("surveys", []):
            surveys.append(analytics_schema.SurveyAnalyticsSummary(**survey_data))

        return analytics_schema.UserSurveysAnalytics(
            total_surveys=analytics.get("total_surveys", 0),
            total_responses=analytics.get("total_responses", 0),
            active_surveys=analytics.get("active_surveys", 0),
            published_surveys=analytics.get("published_surveys", 0),
            average_responses_per_survey=analytics.get("average_responses_per_survey", 0.0),
            surveys=surveys,
        )

    except Exception as e:
        logger.error(f"Error getting user surveys analytics: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.post(
    "/surveys/{survey_id}/analytics/export",
    response_model=analytics_schema.AnalyticsExportResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def export_survey_analytics(
    survey_id: str,
    export_request: analytics_schema.AnalyticsExportRequest,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Export survey analytics in various formats."""
    try:
        logger.info(f"Exporting analytics for survey {survey_id} in {export_request.format} format")

        # Verify survey ownership
        import uuid

        survey_uuid = uuid.UUID(survey_id)
        user_uuid = uuid.UUID(str(current_user.id))

        from Validata_app.models.survey import Survey

        survey = (
            db.query(Survey).filter(Survey.id == survey_uuid, Survey.user_id == user_uuid).first()
        )

        if not survey:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Survey not found or access denied"
            )

        # Generate export ID
        export_id = str(uuid.uuid4())

        # For now, return a placeholder response
        # In a real implementation, this would trigger an async export job
        return analytics_schema.AnalyticsExportResponse(
            export_id=export_id,
            survey_id=survey_id,
            export_type=export_request.export_type,
            format=export_request.format,
            status="processing",
            created_at=datetime.datetime.now(),
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error exporting analytics: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.get(
    "/analytics/export/{export_id}/status",
    response_model=analytics_schema.AnalyticsExportResponse,
    status_code=status.HTTP_200_OK,
)
def get_export_status(
    export_id: str,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Get the status of an analytics export job."""
    try:
        logger.info(f"Getting export status for {export_id}")

        # For now, return a placeholder response
        # In a real implementation, this would check the actual export job status
        return analytics_schema.AnalyticsExportResponse(
            export_id=export_id,
            survey_id="placeholder",
            export_type="overview",
            format="json",
            status="completed",
            download_url=f"/api/v1/analytics/export/{export_id}/download",
            created_at=datetime.datetime.now(),
        )

    except Exception as e:
        logger.error(f"Error getting export status: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )


@router.get(
    "/analytics/export/{export_id}/download",
    status_code=status.HTTP_200_OK,
)
def download_export(
    export_id: str,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    """Download an exported analytics file."""
    try:
        logger.info(f"Downloading export {export_id}")

        # For now, return a placeholder response
        # In a real implementation, this would serve the actual file
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            detail="Export download not yet implemented",
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error downloading export: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error"
        )
