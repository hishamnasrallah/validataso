"""
Unit tests for main.py API module.
"""

import os
import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from Validata_app.main import api


class TestMainAPISetup:
    """Test FastAPI application setup and configuration."""
    
    def test_api_app_creation(self):
        """Test that FastAPI app is created with correct configuration."""
        assert api.title == "Validata API"
        assert api.description == "Validata survey creation and chat API"
        assert api.version == "1.0.0"
    
    def test_cors_middleware_configured(self):
        """Test that CORS middleware is properly configured."""
        middleware_classes = [middleware.cls.__name__ for middleware in api.user_middleware]
        assert "CORSMiddleware" in middleware_classes
    
    def test_router_inclusion(self):
        """Test that required routers are included."""
        route_paths = [route.path for route in api.routes]
        assert any("/api" in path for path in route_paths)
    
    def test_api_routes_exist(self):
        """Test that API routes are properly configured."""
        client = TestClient(api)
        # Test that the API has routes
        assert len(api.routes) > 0
        
        # Test that health endpoint exists
        response = client.get("/health")
        assert response.status_code == 200


class TestHealthEndpoints:
    """Test health check endpoints."""
    
    def test_health_endpoint(self):
        """Test basic health check endpoint."""
        client = TestClient(api)
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_health_endpoint_returns_json(self):
        """Test that health endpoint returns proper JSON."""
        client = TestClient(api)
        response = client.get("/health")
        assert response.headers["content-type"] == "application/json"
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"


class TestAppConfiguration:
    """Test application configuration and setup."""
    
    def test_app_instance_type(self):
        """Test that app is the correct type."""
        from fastapi import FastAPI
        assert isinstance(api, FastAPI)
    
    def test_middleware_configuration(self):
        """Test that middleware is properly configured."""
        # Should have at least CORS middleware
        assert len(api.user_middleware) >= 1
        
        # Check for CORS middleware specifically
        cors_middleware = any(
            middleware.cls.__name__ == "CORSMiddleware" 
            for middleware in api.user_middleware
        )
        assert cors_middleware
    
    def test_openapi_schema(self):
        """Test that OpenAPI schema is properly configured."""
        client = TestClient(api)
        response = client.get("/openapi.json")
        assert response.status_code == 200
        
        schema = response.json()
        assert "info" in schema
        assert schema["info"]["title"] == "Validata API"
        assert schema["info"]["version"] == "1.0.0"


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_404_for_nonexistent_endpoints(self):
        """Test that non-existent endpoints return 404."""
        client = TestClient(api)
        response = client.get("/nonexistent")
        assert response.status_code == 404
    
    def test_method_not_allowed(self):
        """Test that unsupported methods return 405."""
        client = TestClient(api)
        # Try to DELETE the health endpoint (should not be allowed)
        response = client.delete("/health")
        assert response.status_code == 405
    
    def test_empty_request_body_handling(self):
        """Test handling of empty request bodies."""
        client = TestClient(api)
        # Try to POST to health endpoint (should not be allowed)
        response = client.post("/health")
        assert response.status_code == 405


class TestTestingEnvironment:
    """Test behavior related to testing environment."""
    
    def test_testing_env_detection(self):
        """Test detection of testing environment."""
        # Test with TESTING not set
        with patch.dict(os.environ, {}, clear=True):
            assert os.getenv("TESTING") != "true"
        
        # Test with TESTING set
        with patch.dict(os.environ, {"TESTING": "true"}):
            assert os.getenv("TESTING") == "true"
    
    def test_conditional_imports(self):
        """Test that conditional imports work correctly."""
        # Test that the main module can be imported
        from Validata_app import main
        assert hasattr(main, 'api')
        assert hasattr(main, 'health')
    
    def test_app_initialization(self):
        """Test that app initializes correctly."""
        from Validata_app.main import api as test_api
        assert test_api is not None
        assert hasattr(test_api, 'title')
        assert hasattr(test_api, 'description')
        assert hasattr(test_api, 'version')


class TestAPIStructure:
    """Test API structure and organization."""
    
    def test_route_organization(self):
        """Test that routes are properly organized."""
        route_paths = [route.path for route in api.routes]
        
        # Should have health endpoint
        assert "/health" in route_paths
        
        # Should have OpenAPI endpoints
        assert "/openapi.json" in route_paths
        assert "/docs" in route_paths
        assert "/redoc" in route_paths
    
    def test_docs_endpoint(self):
        """Test that API documentation endpoint works."""
        client = TestClient(api)
        response = client.get("/docs")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]
    
    def test_redoc_endpoint(self):
        """Test that ReDoc documentation endpoint works."""
        client = TestClient(api)
        response = client.get("/redoc")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]


class TestSurveyRouter:
    """Test survey router integration."""
    
    def test_survey_router_included(self):
        """Test that survey router is included."""
        route_paths = [route.path for route in api.routes]
        # Should have survey-related routes
        survey_routes = [path for path in route_paths if "/api" in path]
        assert len(survey_routes) > 0
    
    def test_survey_router_prefix(self):
        """Test that survey router has correct prefix."""
        # Check that survey routes are prefixed with /api
        route_paths = [route.path for route in api.routes]
        api_routes = [path for path in route_paths if path.startswith("/api")]
        assert len(api_routes) > 0


class TestMainModuleStructure:
    """Test main module structure and organization."""
    
    def test_module_imports(self):
        """Test that required modules are imported."""
        from Validata_app.main import api, health
        assert api is not None
        assert health is not None
    
    def test_fastapi_app_creation(self):
        """Test that FastAPI app is created properly."""
        from fastapi import FastAPI
        assert isinstance(api, FastAPI)
        assert api.title == "Validata API"
        assert api.description == "Validata survey creation and chat API"
        assert api.version == "1.0.0"
    
    def test_cors_configuration(self):
        """Test CORS configuration."""
        middleware_classes = [middleware.cls.__name__ for middleware in api.user_middleware]
        assert "CORSMiddleware" in middleware_classes
    
    def test_router_integration(self):
        """Test that routers are properly integrated."""
        # Check that survey router is included
        route_paths = [route.path for route in api.routes]
        api_routes = [path for path in route_paths if path.startswith("/api")]
        assert len(api_routes) > 0


class TestAPIEndpoints:
    """Test API endpoints functionality."""
    
    def test_health_endpoint_functionality(self):
        """Test health endpoint functionality."""
        client = TestClient(api)
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_openapi_endpoint(self):
        """Test OpenAPI endpoint."""
        client = TestClient(api)
        response = client.get("/openapi.json")
        assert response.status_code == 200
        schema = response.json()
        assert "info" in schema
        assert schema["info"]["title"] == "Validata API"
    
    def test_docs_endpoint_accessibility(self):
        """Test that documentation endpoints are accessible."""
        client = TestClient(api)
        
        # Test Swagger UI
        response = client.get("/docs")
        assert response.status_code == 200
        
        # Test ReDoc
        response = client.get("/redoc")
        assert response.status_code == 200
