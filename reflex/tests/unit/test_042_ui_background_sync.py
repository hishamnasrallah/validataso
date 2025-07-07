import pytest
from surveychat_app.state.app_state import AppState

class TestUIBackgroundSync:
    @pytest.fixture
    def chat_state(self) -> AppState:
        """Create a fresh AppState instance for each test with proper isolation."""
        return AppState() 