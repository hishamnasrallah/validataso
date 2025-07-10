"""Simple and focused tests for main.py that work with the current environment."""

import os
import pytest
from unittest.mock import patch, Mock
from fastapi.testclient import TestClient

from Validata_app.main import api, app


class TestMainBasicFunctionality:
    """Test basic main.py functionality that doesn't require test environment."""
    
    def test_api_initialization(self):
        """Test that the API is properly initialized."""
        assert api.title == "Validata API"
        assert api.description == "Validata survey creation and chat API"
        assert api.version == "1.0.0"
    
    def test_app_variable_exists(self):
        """Test that app variable is defined."""
        assert app is not None
    
    def test_health_endpoint(self):
        """Test the basic health endpoint."""
        client = TestClient(api)
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_cors_middleware_present(self):
        """Test that CORS middleware is configured."""
        # Check that middleware is present in the app
        assert hasattr(api, 'user_middleware')
        assert len(api.user_middleware) > 0
    
    def test_routes_include_health(self):
        """Test that health route is included."""
        client = TestClient(api)
        response = client.get("/health")
        assert response.status_code == 200
    
    def test_routes_include_surveys_router(self):
        """Test that surveys router is included."""
        # Check that the surveys router is included in the app
        route_paths = [route.path for route in api.routes]
        # Should have some survey-related routes
        assert any("/api" in path for path in route_paths)


@patch.dict(os.environ, {"TESTING": "true"})
class TestMainWithTestingEnvironment:
    """Test main.py functionality when TESTING environment is set."""
    
    @pytest.fixture(autouse=True)
    def setup_testing_env(self):
        """Set up testing environment for all tests in this class."""
        # Import a fresh instance with TESTING=true already set
        import importlib
        from Validata_app import main
        importlib.reload(main)
        self.api = main.api
        yield
        # Cleanup: reload again to restore normal state
        importlib.reload(main)
    
    def test_health_endpoints_available(self):
        """Test that health endpoints are available in testing mode."""
        client = TestClient(self.api)
        
        # Test health/live
        response = client.get("/health/live")
        assert response.status_code == 200
        assert response.json() == {"status": "alive"}
        
        # Test health/ready
        response = client.get("/health/ready")
        assert response.status_code == 200
        assert response.json() == {"status": "ready"}
    
    def test_index_html_endpoint(self):
        """Test the index HTML endpoint."""
        client = TestClient(self.api)
        response = client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
        assert "Welcome to Validata" in response.text
    
    def test_auth_endpoints_available(self):
        """Test that auth endpoints are available in testing mode."""
        client = TestClient(self.api)
        
        # Test register endpoint
        payload = {"email": "test@example.com", "password": "testpass123"}
        response = client.post("/api/v1/auth/users/", json=payload)
        assert response.status_code == 200
        
        # Test login endpoint
        login_data = {"username": "test@example.com", "password": "testpass123"}
        response = client.post("/api/v1/auth/token", data=login_data)
        assert response.status_code == 200
        assert "access_token" in response.json()
    
    def test_register_validation(self):
        """Test user registration validation."""
        client = TestClient(self.api)
        
        # Test missing email
        payload = {"password": "testpass123"}
        response = client.post("/api/v1/auth/users/", json=payload)
        assert response.status_code == 400
        assert "Missing email or password" in response.json()["detail"]
        
        # Test missing password
        payload = {"email": "test@example.com"}
        response = client.post("/api/v1/auth/users/", json=payload)
        assert response.status_code == 400
        assert "Missing email or password" in response.json()["detail"]
    
    def test_survey_endpoints_require_auth(self):
        """Test that survey endpoints require authentication."""
        client = TestClient(self.api)
        
        # Test without token
        response = client.get("/api/v1/surveys")
        assert response.status_code == 401
        assert "Not authenticated" in response.json()["detail"]
        
        # Test with invalid token
        headers = {"Authorization": "Bearer invalid_token"}
        response = client.get("/api/v1/surveys", headers=headers)
        assert response.status_code == 401
        assert "Invalid token" in response.json()["detail"]
    
    def test_survey_creation_flow(self):
        """Test basic survey creation flow."""
        client = TestClient(self.api)
        
        # Register user
        register_payload = {"email": "test@example.com", "password": "testpass123"}
        client.post("/api/v1/auth/users/", json=register_payload)
        
        # Login
        login_data = {"username": "test@example.com", "password": "testpass123"}
        login_response = client.post("/api/v1/auth/token", data=login_data)
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        
        # Create survey
        survey_data = {
            "title": "Test Survey",
            "description": "A test survey",
            "questions": [{"text": "Test question?", "type": "text"}]
        }
        response = client.post("/api/v1/surveys", json=survey_data, headers=headers)
        assert response.status_code == 200
        assert response.json()["title"] == "Test Survey"
    
    def test_admin_endpoints_require_admin_role(self):
        """Test that admin endpoints require admin role."""
        client = TestClient(self.api)
        
        # Login as admin
        login_data = {"username": "admin@example.com", "password": "adminpass"}
        login_response = client.post("/api/v1/auth/token", data=login_data)
        admin_token = login_response.json()["access_token"]
        admin_headers = {"Authorization": f"Bearer {admin_token}"}
        
        # Test admin dashboard
        response = client.get("/api/v1/admin/dashboard", headers=admin_headers)
        assert response.status_code == 200
        assert "total_surveys" in response.json()
        
        # Test admin users list
        response = client.get("/api/v1/admin/users/", headers=admin_headers)
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_admin_endpoints_reject_regular_users(self):
        """Test that admin endpoints reject regular users."""
        client = TestClient(self.api)
        
        # Register regular user
        register_payload = {"email": "regular@example.com", "password": "regularpass"}
        client.post("/api/v1/auth/users/", json=register_payload)
        
        # Login as regular user
        login_data = {"username": "regular@example.com", "password": "regularpass"}
        login_response = client.post("/api/v1/auth/token", data=login_data)
        regular_token = login_response.json()["access_token"]
        regular_headers = {"Authorization": f"Bearer {regular_token}"}
        
        # Test admin dashboard - should be forbidden
        response = client.get("/api/v1/admin/dashboard", headers=regular_headers)
        assert response.status_code == 403
        assert "Admin access required" in response.json()["detail"]
    
    def test_survey_public_endpoints(self):
        """Test public survey endpoints."""
        client = TestClient(self.api)
        
        # Get public surveys
        response = client.get("/api/v1/surveys/public")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        
        # Should have at least the sample survey
        surveys = response.json()
        assert len(surveys) >= 1
        assert any("Sample" in s.get("title", "") for s in surveys)
    
    def test_survey_response_submission(self):
        """Test survey response submission."""
        client = TestClient(self.api)
        
        # Use the sample survey which should be published
        survey_id = "sample-survey-1"
        response_data = {
            "answers": [
                {"question_id": 1, "value": "Very Satisfied"},
                {"question_id": 2, "value": "Great service!"}
            ]
        }
        
        response = client.post(f"/api/v1/surveys/{survey_id}/responses", json=response_data)
        assert response.status_code == 200
        assert "id" in response.json()
        assert response.json()["survey_id"] == survey_id


class TestMainEnvironmentBehavior:
    """Test environment-specific behavior."""
    
    def test_without_testing_environment(self):
        """Test behavior when TESTING environment is not set."""
        # Test with TESTING not set
        with patch.dict(os.environ, {}, clear=True):
            # Import fresh instance
            import importlib
            from Validata_app import main
            importlib.reload(main)
            
            client = TestClient(main.api)
            
            # Basic health endpoint should still work
            response = client.get("/health")
            assert response.status_code == 200
            
            # Test endpoints should not be available
            response = client.get("/health/live")
            assert response.status_code == 404
    
    def test_with_testing_environment(self):
        """Test behavior when TESTING environment is set."""
        with patch.dict(os.environ, {"TESTING": "true"}):
            # Import fresh instance
            import importlib
            from Validata_app import main
            importlib.reload(main)
            
            client = TestClient(main.api)
            
            # Test endpoints should be available
            response = client.get("/health/live")
            assert response.status_code == 200
            
            response = client.get("/health/ready")
            assert response.status_code == 200


class TestMainModuleStructure:
    """Test the module structure and imports."""
    
    def test_fastapi_imports(self):
        """Test that FastAPI imports are working."""
        from Validata_app.main import api
        from fastapi import FastAPI
        assert isinstance(api, FastAPI)
    
    def test_cors_middleware_import(self):
        """Test CORS middleware import."""
        from fastapi.middleware.cors import CORSMiddleware
        assert CORSMiddleware is not None
    
    def test_surveys_router_import(self):
        """Test surveys router import."""
        from Validata_app.api.surveys import router
        assert router is not None
    
    def test_reflex_import_fallback(self):
        """Test that reflex import fallback works."""
        # This test verifies that the try/except block works
        from Validata_app.main import app
        assert app is not None


class TestMainAPISetupDetails:
    """Test detailed API setup and configuration."""
    
    def test_api_title_and_description(self):
        """Test API title and description."""
        assert api.title == "Validata API"
        assert api.description == "Validata survey creation and chat API"
        assert api.version == "1.0.0"
    
    def test_api_routes_structure(self):
        """Test API routes structure."""
        route_paths = [route.path for route in api.routes]
        
        # Should have basic routes
        assert "/health" in route_paths
        
        # Should have survey routes from included router
        assert any("/api" in path for path in route_paths)
    
    def test_middleware_configuration(self):
        """Test middleware configuration."""
        # Should have middleware configured
        assert hasattr(api, 'user_middleware')
        
        # Should have at least one middleware (CORS)
        assert len(api.user_middleware) > 0
    
    def test_openapi_schema(self):
        """Test OpenAPI schema generation."""
        client = TestClient(api)
        response = client.get("/openapi.json")
        assert response.status_code == 200
        
        schema = response.json()
        assert schema["info"]["title"] == "Validata API"
        assert schema["info"]["version"] == "1.0.0"
    
    def test_docs_endpoint(self):
        """Test documentation endpoint."""
        client = TestClient(api)
        response = client.get("/docs")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
    
    def test_redoc_endpoint(self):
        """Test ReDoc endpoint."""
        client = TestClient(api)
        response = client.get("/redoc")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"] 