# Survey Analytics API

This document describes the comprehensive analytics API for the Validata survey platform. The analytics API provides detailed insights into survey performance, response patterns, and user behavior.

## Overview

The analytics API is built on top of the existing survey and response data, providing:

- **Survey Overview Analytics**: High-level metrics and performance indicators
- **Response Trends**: Time-based analysis of survey responses
- **Question Analytics**: Detailed analysis of individual question performance
- **Demographic Analytics**: Respondent behavior and device analysis
- **User Dashboard**: Overview of all surveys owned by a user
- **Export Functionality**: Data export in various formats

## Authentication

All analytics endpoints require authentication. Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Base URL

```
/api/v1/analytics
```

## Endpoints

### 1. Survey Analytics Overview

Get comprehensive analytics overview for a specific survey.

**Endpoint:** `GET /surveys/{survey_id}/analytics/overview`

**Parameters:**
- `survey_id` (path): UUID of the survey

**Response:**
```json
{
  "survey_id": "uuid",
  "survey_title": "Customer Satisfaction Survey",
  "total_responses": 150,
  "total_questions": 10,
  "completion_rate": 85.5,
  "recent_responses": 25,
  "avg_responses_per_day": 3.2,
  "survey_status": "active",
  "created_at": "2024-01-01T00:00:00Z",
  "last_response_at": "2024-01-15T12:00:00Z"
}
```

**Example:**
```bash
curl -X GET "https://localhost:8000/api/v1/analytics/surveys/123e4567-e89b-12d3-a456-426614174000/analytics/overview" \
  -H "Authorization: Bearer your-jwt-token"
```

### 2. Response Trends

Get response trends over time for a survey.

**Endpoint:** `GET /surveys/{survey_id}/analytics/trends`

**Parameters:**
- `survey_id` (path): UUID of the survey
- `days` (query): Number of days to analyze (1-365, default: 30)

**Response:**
```json
[
  {
    "date": "2024-01-01",
    "responses": 5,
    "cumulative": 5
  },
  {
    "date": "2024-01-02",
    "responses": 3,
    "cumulative": 8
  }
]
```

**Example:**
```bash
curl -X GET "https://localhost:8000/api/v1/analytics/surveys/123e4567-e89b-12d3-a456-426614174000/analytics/trends?days=7" \
  -H "Authorization: Bearer your-jwt-token"
```

### 3. Question Analytics

Get detailed analytics for each question in a survey.

**Endpoint:** `GET /surveys/{survey_id}/analytics/questions`

**Parameters:**
- `survey_id` (path): UUID of the survey

**Response:**
```json
{
  "total_responses": 150,
  "questions": {
    "q1": {
      "question_text": "What is your favorite color?",
      "question_type": "multiple_choice",
      "stats": {
        "response_count": 150,
        "response_rate": 100.0,
        "answer_distribution": {
          "Red": 45,
          "Blue": 35,
          "Green": 20
        },
        "total_answers": 150,
        "most_common_answer": "Red",
        "answer_options": ["Red", "Blue", "Green"]
      }
    },
    "q2": {
      "question_text": "Rate your satisfaction (1-5)",
      "question_type": "rating",
      "stats": {
        "response_count": 150,
        "response_rate": 100.0,
        "answer_distribution": {
          "1": 5,
          "2": 10,
          "3": 25,
          "4": 60,
          "5": 50
        },
        "total_answers": 150,
        "average_rating": 4.0,
        "min_rating": 1.0,
        "max_rating": 5.0
      }
    }
  }
}
```

**Example:**
```bash
curl -X GET "https://localhost:8000/api/v1/analytics/surveys/123e4567-e89b-12d3-a456-426614174000/analytics/questions" \
  -H "Authorization: Bearer your-jwt-token"
```

### 4. Demographic Analytics

Get demographic and behavioral analytics for survey responses.

**Endpoint:** `GET /surveys/{survey_id}/analytics/demographics`

**Parameters:**
- `survey_id` (path): UUID of the survey

**Response:**
```json
{
  "total_responses": 150,
  "respondents_with_names": 120,
  "respondents_with_emails": 110,
  "unique_ip_addresses": 145,
  "device_types": {
    "desktop": 80,
    "mobile": 50,
    "tablet": 15,
    "unknown": 5
  },
  "completion_times": [120, 180, 90, 150],
  "response_rate_by_day": {
    "Monday": 25,
    "Tuesday": 30,
    "Wednesday": 35,
    "Thursday": 20,
    "Friday": 15,
    "Saturday": 10,
    "Sunday": 15
  },
  "geographic_distribution": {
    "unique_locations": 45
  }
}
```

**Example:**
```bash
curl -X GET "https://localhost:8000/api/v1/analytics/surveys/123e4567-e89b-12d3-a456-426614174000/analytics/demographics" \
  -H "Authorization: Bearer your-jwt-token"
```

### 5. User Surveys Analytics

Get analytics overview for all surveys owned by the current user.

**Endpoint:** `GET /analytics/user/surveys`

**Response:**
```json
{
  "total_surveys": 5,
  "total_responses": 450,
  "active_surveys": 3,
  "published_surveys": 2,
  "average_responses_per_survey": 90.0,
  "surveys": [
    {
      "survey_id": "123e4567-e89b-12d3-a456-426614174000",
      "title": "Customer Satisfaction Survey",
      "status": "active",
      "is_published": true,
      "total_responses": 150,
      "recent_responses": 25,
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-15T12:00:00Z"
    }
  ]
}
```

**Example:**
```bash
curl -X GET "https://localhost:8000/api/v1/analytics/analytics/user/surveys" \
  -H "Authorization: Bearer your-jwt-token"
```

### 6. Export Analytics

Export survey analytics in various formats.

**Endpoint:** `POST /surveys/{survey_id}/analytics/export`

**Parameters:**
- `survey_id` (path): UUID of the survey

**Request Body:**
```json
{
  "survey_id": "123e4567-e89b-12d3-a456-426614174000",
  "export_type": "overview",
  "date_from": "2024-01-01",
  "date_to": "2024-01-31",
  "format": "json"
}
```

**Export Types:**
- `overview`: Survey overview analytics
- `trends`: Response trends data
- `questions`: Question-level analytics
- `demographics`: Demographic analytics

**Formats:**
- `json`: JSON format (default)
- `csv`: CSV format
- `pdf`: PDF report (future)

**Response:**
```json
{
  "export_id": "export-uuid",
  "survey_id": "123e4567-e89b-12d3-a456-426614174000",
  "export_type": "overview",
  "format": "json",
  "status": "processing",
  "created_at": "2024-01-15T12:00:00Z"
}
```

**Example:**
```bash
curl -X POST "https://localhost:8000/api/v1/analytics/surveys/123e4567-e89b-12d3-a456-426614174000/analytics/export" \
  -H "Authorization: Bearer your-jwt-token" \
  -H "Content-Type: application/json" \
  -d '{
    "export_type": "overview",
    "format": "json"
  }'
```

### 7. Export Status

Check the status of an export job.

**Endpoint:** `GET /analytics/export/{export_id}/status`

**Parameters:**
- `export_id` (path): UUID of the export job

**Response:**
```json
{
  "export_id": "export-uuid",
  "survey_id": "123e4567-e89b-12d3-a456-426614174000",
  "export_type": "overview",
  "format": "json",
  "status": "completed",
  "download_url": "/api/v1/analytics/export/export-uuid/download",
  "created_at": "2024-01-15T12:00:00Z"
}
```

**Example:**
```bash
curl -X GET "https://localhost:8000/api/v1/analytics/analytics/export/export-uuid/status" \
  -H "Authorization: Bearer your-jwt-token"
```

### 8. Download Export

Download an exported analytics file.

**Endpoint:** `GET /analytics/export/{export_id}/download`

**Note:** This endpoint is currently not implemented and will return a 501 status.

## Error Handling

The API uses standard HTTP status codes:

- `200`: Success
- `202`: Accepted (for async operations like exports)
- `400`: Bad Request
- `401`: Unauthorized
- `404`: Not Found
- `422`: Validation Error
- `500`: Internal Server Error
- `501`: Not Implemented

**Error Response Format:**
```json
{
  "detail": "Error message description"
}
```

## Rate Limiting

Currently, no rate limiting is implemented. This may be added in future versions.

## Data Privacy

- All analytics data is scoped to the authenticated user
- Users can only access analytics for surveys they own
- No personally identifiable information is exposed in analytics responses
- IP addresses are only used for geographic distribution analysis

## Frontend Integration Examples

### React/TypeScript Example

```typescript
interface SurveyAnalytics {
  survey_id: string;
  survey_title: string;
  total_responses: number;
  completion_rate: number;
  recent_responses: number;
}

class AnalyticsAPI {
  private baseUrl = 'https://localhost:8000/api/v1/analytics';
  private token: string;

  constructor(token: string) {
    this.token = token;
  }

  async getSurveyOverview(surveyId: string): Promise<SurveyAnalytics> {
    const response = await fetch(
      `${this.baseUrl}/surveys/${surveyId}/analytics/overview`,
      {
        headers: {
          'Authorization': `Bearer ${this.token}`,
          'Content-Type': 'application/json'
        }
      }
    );

    if (!response.ok) {
      throw new Error(`Analytics API error: ${response.statusText}`);
    }

    return response.json();
  }

  async getResponseTrends(surveyId: string, days: number = 30) {
    const response = await fetch(
      `${this.baseUrl}/surveys/${surveyId}/analytics/trends?days=${days}`,
      {
        headers: {
          'Authorization': `Bearer ${this.token}`,
          'Content-Type': 'application/json'
        }
      }
    );

    if (!response.ok) {
      throw new Error(`Analytics API error: ${response.statusText}`);
    }

    return response.json();
  }
}

// Usage
const analyticsAPI = new AnalyticsAPI(userToken);

// Get survey overview
const overview = await analyticsAPI.getSurveyOverview(surveyId);
console.log(`Survey has ${overview.total_responses} responses`);

// Get response trends
const trends = await analyticsAPI.getResponseTrends(surveyId, 7);
console.log('Response trends:', trends);
```

### JavaScript Example

```javascript
class AnalyticsService {
  constructor(baseUrl, token) {
    this.baseUrl = baseUrl;
    this.token = token;
  }

  async fetchAnalytics(endpoint, options = {}) {
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      headers: {
        'Authorization': `Bearer ${this.token}`,
        'Content-Type': 'application/json',
        ...options.headers
      },
      ...options
    });

    if (!response.ok) {
      throw new Error(`Analytics API error: ${response.statusText}`);
    }

    return response.json();
  }

  async getQuestionAnalytics(surveyId) {
    return this.fetchAnalytics(`/surveys/${surveyId}/analytics/questions`);
  }

  async getDemographics(surveyId) {
    return this.fetchAnalytics(`/surveys/${surveyId}/analytics/demographics`);
  }

  async exportAnalytics(surveyId, exportType, format = 'json') {
    return this.fetchAnalytics(`/surveys/${surveyId}/analytics/export`, {
      method: 'POST',
      body: JSON.stringify({
        export_type: exportType,
        format: format
      })
    });
  }
}

// Usage
const analytics = new AnalyticsService(
  'https://localhost:8000/api/v1/analytics',
  userToken
);

// Get question analytics
analytics.getQuestionAnalytics(surveyId)
  .then(data => {
    console.log('Question analytics:', data);
  })
  .catch(error => {
    console.error('Error fetching analytics:', error);
  });
```

## Future Enhancements

The following features are planned for future releases:

1. **Real-time Analytics**: WebSocket-based real-time analytics updates
2. **Advanced Filtering**: Date range filters, response filtering
3. **Comparative Analytics**: Compare multiple surveys
4. **Custom Dashboards**: User-defined analytics views
5. **Advanced Export Formats**: Excel, PowerPoint, custom templates
6. **Analytics Alerts**: Notifications for significant changes
7. **Predictive Analytics**: Response rate predictions
8. **A/B Testing Analytics**: Compare survey variations

## Support

For questions or issues with the analytics API, please refer to:

1. API documentation at `/docs` (Swagger UI)
2. ReDoc documentation at `/redoc`
3. OpenAPI specification at `/openapi.json` 