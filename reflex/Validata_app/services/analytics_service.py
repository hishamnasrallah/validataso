"""Service for survey analytics and reporting."""

import logging
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Any
from sqlalchemy.orm import Session
from sqlalchemy import func, desc, and_
from collections import defaultdict, Counter

from Validata_app.models.survey import Survey
from Validata_app.models.survey_response import SurveyResponse
from Validata_app.models.survey_question import SurveyQuestion
from Validata_app.models.user import User

logger = logging.getLogger(__name__)


def get_survey_analytics_overview(db: Session, survey_id: str, user_id: str) -> Dict[str, Any]:
    """Get comprehensive analytics overview for a survey."""
    try:
        logger.info(f"Getting analytics overview for survey {survey_id}")

        import uuid

        survey_uuid = uuid.UUID(survey_id)
        user_uuid = uuid.UUID(user_id)

        # Verify survey ownership
        survey = (
            db.query(Survey)
            .filter(and_(Survey.id == survey_uuid, Survey.user_id == user_uuid))
            .first()
        )

        if not survey:
            logger.warning(f"Survey {survey_id} not found or not owned by user {user_id}")
            return {}

        # Get all responses for this survey
        responses = db.query(SurveyResponse).filter(SurveyResponse.survey_id == survey_uuid).all()

        # Calculate basic metrics
        total_responses = len(responses)
        total_questions = len(survey.questions) if survey.questions else 0

        # Calculate completion rate (responses with all questions answered)
        completed_responses = 0
        if total_questions > 0:
            for response in responses:
                if response.responses and len(response.responses) >= total_questions:
                    completed_responses += 1

        completion_rate = (
            (completed_responses / total_responses * 100) if total_responses > 0 else 0
        )

        # Calculate response trends (last 30 days)
        thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
        recent_responses = [r for r in responses if r.submitted_at >= thirty_days_ago]
        recent_count = len(recent_responses)

        # Calculate average responses per day
        if survey.created_at:
            days_since_creation = (datetime.now(timezone.utc) - survey.created_at).days
            avg_responses_per_day = total_responses / max(days_since_creation, 1)
        else:
            avg_responses_per_day = 0

        analytics = {
            "survey_id": survey_id,
            "survey_title": survey.title,
            "total_responses": total_responses,
            "total_questions": total_questions,
            "completion_rate": round(completion_rate, 2),
            "recent_responses": recent_count,
            "avg_responses_per_day": round(avg_responses_per_day, 2),
            "survey_status": survey.status,
            "created_at": survey.created_at.isoformat() if survey.created_at else None,
            "last_response_at": (
                max([r.submitted_at for r in responses]).isoformat() if responses else None
            ),
        }

        logger.info(
            f"Analytics overview calculated for survey {survey_id}: {total_responses} responses"
        )
        return analytics

    except Exception as e:
        logger.error(f"Error getting analytics overview for survey {survey_id}: {str(e)}")
        return {}


def get_response_trends(
    db: Session, survey_id: str, user_id: str, days: int = 30
) -> List[Dict[str, Any]]:
    """Get response trends over time for a survey."""
    try:
        logger.info(f"Getting response trends for survey {survey_id} over {days} days")

        import uuid

        survey_uuid = uuid.UUID(survey_id)
        user_uuid = uuid.UUID(user_id)

        # Verify survey ownership
        survey = (
            db.query(Survey)
            .filter(and_(Survey.id == survey_uuid, Survey.user_id == user_uuid))
            .first()
        )

        if not survey:
            logger.warning(f"Survey {survey_id} not found or not owned by user {user_id}")
            return []

        # Get responses within the specified time period
        start_date = datetime.now(timezone.utc) - timedelta(days=days)
        responses = (
            db.query(SurveyResponse)
            .filter(
                and_(
                    SurveyResponse.survey_id == survey_uuid,
                    SurveyResponse.submitted_at >= start_date,
                )
            )
            .all()
        )

        # Group responses by date
        date_counts = defaultdict(int)
        for response in responses:
            date_str = response.submitted_at.strftime("%Y-%m-%d")
            date_counts[date_str] += 1

        # Create trend data
        trends = []
        for i in range(days):
            date = (datetime.now(timezone.utc) - timedelta(days=i)).strftime("%Y-%m-%d")
            count = date_counts.get(date, 0)
            trends.append(
                {
                    "date": date,
                    "responses": count,
                    "cumulative": sum(date_counts.get(d, 0) for d in date_counts if d <= date),
                }
            )

        # Reverse to show oldest first
        trends.reverse()

        logger.info(f"Response trends calculated for survey {survey_id}: {len(trends)} data points")
        return trends

    except Exception as e:
        logger.error(f"Error getting response trends for survey {survey_id}: {str(e)}")
        return []


def get_question_analytics(db: Session, survey_id: str, user_id: str) -> Dict[str, Any]:
    """Get detailed analytics for each question in a survey."""
    try:
        logger.info(f"Getting question analytics for survey {survey_id}")

        import uuid

        survey_uuid = uuid.UUID(survey_id)
        user_uuid = uuid.UUID(user_id)

        # Verify survey ownership
        survey = (
            db.query(Survey)
            .filter(and_(Survey.id == survey_uuid, Survey.user_id == user_uuid))
            .first()
        )

        if not survey:
            logger.warning(f"Survey {survey_id} not found or not owned by user {user_id}")
            return {}

        # Get all responses
        responses = db.query(SurveyResponse).filter(SurveyResponse.survey_id == survey_uuid).all()

        total_responses = len(responses)
        if total_responses == 0:
            return {"total_responses": 0, "questions": {}}

        # Get questions from survey
        questions = survey.questions if survey.questions else []

        question_analytics = {}

        for question in questions:
            question_id = question.get("id", "")
            question_text = question.get("question_text", "")
            question_type = question.get("question_type", "")

            # Count responses for this question
            question_responses = 0
            answer_counts = Counter()
            answer_values = []

            for response in responses:
                if response.responses and question_id in response.responses:
                    question_responses += 1
                    answer = response.responses[question_id]

                    if isinstance(answer, list):
                        # Multiple choice
                        for item in answer:
                            answer_counts[str(item)] += 1
                        answer_values.extend(answer)
                    else:
                        # Single answer
                        answer_counts[str(answer)] += 1
                        answer_values.append(answer)

            # Calculate response rate
            response_rate = (
                (question_responses / total_responses * 100) if total_responses > 0 else 0
            )

            # Calculate statistics based on question type
            stats = {
                "response_count": question_responses,
                "response_rate": round(response_rate, 2),
                "answer_distribution": dict(answer_counts),
                "total_answers": len(answer_values),
            }

            # Add type-specific analytics
            if question_type == "rating":
                if answer_values:
                    numeric_values = [
                        float(v) for v in answer_values if str(v).replace(".", "").isdigit()
                    ]
                    if numeric_values:
                        stats["average_rating"] = round(
                            sum(numeric_values) / len(numeric_values), 2
                        )
                        stats["min_rating"] = min(numeric_values)
                        stats["max_rating"] = max(numeric_values)

            elif question_type == "number":
                if answer_values:
                    numeric_values = [
                        float(v) for v in answer_values if str(v).replace(".", "").isdigit()
                    ]
                    if numeric_values:
                        stats["average_value"] = round(sum(numeric_values) / len(numeric_values), 2)
                        stats["min_value"] = min(numeric_values)
                        stats["max_value"] = max(numeric_values)

            elif question_type == "multiple_choice":
                stats["most_common_answer"] = (
                    answer_counts.most_common(1)[0][0] if answer_counts else None
                )
                stats["answer_options"] = question.get("options", [])

            question_analytics[question_id] = {
                "question_text": question_text,
                "question_type": question_type,
                "stats": stats,
            }

        result = {"total_responses": total_responses, "questions": question_analytics}

        logger.info(
            f"Question analytics calculated for survey {survey_id}: {len(question_analytics)} questions"
        )
        return result

    except Exception as e:
        logger.error(f"Error getting question analytics for survey {survey_id}: {str(e)}")
        return {}


def get_demographic_analytics(db: Session, survey_id: str, user_id: str) -> Dict[str, Any]:
    """Get demographic analytics for survey responses."""
    try:
        logger.info(f"Getting demographic analytics for survey {survey_id}")

        import uuid

        survey_uuid = uuid.UUID(survey_id)
        user_uuid = uuid.UUID(user_id)

        # Verify survey ownership
        survey = (
            db.query(Survey)
            .filter(and_(Survey.id == survey_uuid, Survey.user_id == user_uuid))
            .first()
        )

        if not survey:
            logger.warning(f"Survey {survey_id} not found or not owned by user {user_id}")
            return {}

        # Get all responses
        responses = db.query(SurveyResponse).filter(SurveyResponse.survey_id == survey_uuid).all()

        total_responses = len(responses)
        if total_responses == 0:
            return {"total_responses": 0, "demographics": {}}

        # Collect demographic data
        respondent_names = [r.respondent_name for r in responses if r.respondent_name]
        respondent_emails = [r.respondent_email for r in responses if r.respondent_email]
        ip_addresses = [r.ip_address for r in responses if r.ip_address]
        user_agents = [r.user_agent for r in responses if r.user_agent]

        # Calculate completion times (if we had start/end times)
        completion_times = []  # Would need to track start/end times

        # Analyze user agents for device/browser info
        device_types = {"desktop": 0, "mobile": 0, "tablet": 0, "unknown": 0}
        for ua in user_agents:
            ua_lower = ua.lower()
            if "mobile" in ua_lower:
                device_types["mobile"] += 1
            elif "tablet" in ua_lower or "ipad" in ua_lower:
                device_types["tablet"] += 1
            elif "desktop" in ua_lower or "windows" in ua_lower or "mac" in ua_lower:
                device_types["desktop"] += 1
            else:
                device_types["unknown"] += 1

        demographics = {
            "total_responses": total_responses,
            "respondents_with_names": len(respondent_names),
            "respondents_with_emails": len(respondent_emails),
            "unique_ip_addresses": len(set(ip_addresses)),
            "device_types": device_types,
            "completion_times": completion_times,
            "response_rate_by_day": _calculate_daily_response_rate(responses),
            "geographic_distribution": _analyze_geographic_distribution(ip_addresses),
        }

        logger.info(f"Demographic analytics calculated for survey {survey_id}")
        return demographics

    except Exception as e:
        logger.error(f"Error getting demographic analytics for survey {survey_id}: {str(e)}")
        return {}


def get_user_surveys_analytics(db: Session, user_id: str) -> Dict[str, Any]:
    """Get analytics overview for all surveys owned by a user."""
    try:
        logger.info(f"Getting user surveys analytics for user {user_id}")

        import uuid

        user_uuid = uuid.UUID(user_id)

        # Get all surveys for the user
        surveys = db.query(Survey).filter(Survey.user_id == user_uuid).all()

        total_surveys = len(surveys)
        total_responses = 0
        active_surveys = 0
        published_surveys = 0

        survey_analytics = []

        for survey in surveys:
            # Count responses for this survey
            response_count = (
                db.query(SurveyResponse).filter(SurveyResponse.survey_id == survey.id).count()
            )

            total_responses += response_count

            # Count by status
            if survey.status == "active":
                active_surveys += 1
            if survey.is_published:
                published_surveys += 1

            # Get recent activity (last 7 days)
            week_ago = datetime.now(timezone.utc) - timedelta(days=7)
            recent_responses = (
                db.query(SurveyResponse)
                .filter(
                    and_(
                        SurveyResponse.survey_id == survey.id,
                        SurveyResponse.submitted_at >= week_ago,
                    )
                )
                .count()
            )

            survey_analytics.append(
                {
                    "survey_id": str(survey.id),
                    "title": survey.title,
                    "status": survey.status,
                    "is_published": survey.is_published,
                    "total_responses": response_count,
                    "recent_responses": recent_responses,
                    "created_at": survey.created_at.isoformat() if survey.created_at else None,
                    "updated_at": survey.updated_at.isoformat() if survey.updated_at else None,
                }
            )

        # Sort by recent activity
        survey_analytics.sort(key=lambda x: x["recent_responses"], reverse=True)

        result = {
            "total_surveys": total_surveys,
            "total_responses": total_responses,
            "active_surveys": active_surveys,
            "published_surveys": published_surveys,
            "average_responses_per_survey": round(total_responses / max(total_surveys, 1), 2),
            "surveys": survey_analytics,
        }

        logger.info(
            f"User surveys analytics calculated for user {user_id}: {total_surveys} surveys"
        )
        return result

    except Exception as e:
        logger.error(f"Error getting user surveys analytics for user {user_id}: {str(e)}")
        return {}


def _calculate_daily_response_rate(responses: List[SurveyResponse]) -> Dict[str, int]:
    """Calculate response rate by day of week."""
    daily_counts = defaultdict(int)
    for response in responses:
        day = response.submitted_at.strftime("%A")
        daily_counts[day] += 1
    return dict(daily_counts)


def _analyze_geographic_distribution(ip_addresses: List[str]) -> Dict[str, int]:
    """Analyze geographic distribution based on IP addresses."""
    # This would typically use a geolocation service
    # For now, return a simple count by IP
    return {"unique_locations": len(set(ip_addresses))}
