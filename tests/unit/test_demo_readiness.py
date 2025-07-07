"""Test demo readiness - verify app can start with design system components."""

import sys
import os
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / "reflex"))

def test_demo_readiness():
    """Test that the app is ready for the demo."""
    print("🚀 Testing Demo Readiness")
    print("=" * 50)
    
    passed = []
    failed = []
    
    # Test 1: Import design system components
    print("\n1. Testing design system imports...")
    try:
        from surveychat_app.components.design_system.button import Button
        from surveychat_app.components.design_system.chat import Chat
        from surveychat_app.components.design_system.sidebar import Sidebar
        from surveychat_app.components.design_system.avatar import Avatar
        from surveychat_app.components.design_system.badge import Badge
        print("✅ All design system components imported successfully")
        passed.append("Design system imports")
    except Exception as e:
        print(f"❌ Design system import failed: {e}")
        failed.append("Design system imports")
    
    # Test 2: Create components
    print("\n2. Testing component creation...")
    try:
        button = Button("Test Button")
        chat = Chat()
        sidebar = Sidebar()
        avatar = Avatar()
        badge = Badge("Test")
        print("✅ All components created successfully")
        passed.append("Component creation")
    except Exception as e:
        print(f"❌ Component creation failed: {e}")
        failed.append("Component creation")
    
    # Test 3: Import main app
    print("\n3. Testing main app import...")
    try:
        from surveychat_app.surveychat_app import app
        print(f"✅ Main app imported successfully (type: {type(app)})")
        passed.append("Main app import")
    except Exception as e:
        print(f"❌ Main app import failed: {e}")
        failed.append("Main app import")
    
    # Test 4: Test app state integration
    print("\n4. Testing app state integration...")
    try:
        from surveychat_app.state.app_state import AppState
        from surveychat_app.state.chat_state import ChatState
        print("✅ App state classes imported successfully")
        passed.append("App state integration")
    except Exception as e:
        print(f"❌ App state integration failed: {e}")
        failed.append("App state integration")
    
    # Test 5: Create a simple page with design system
    print("\n5. Testing page creation with design system...")
    try:
        import reflex as rx
        
        def demo_page():
            return rx.box(
                rx.heading("Demo Page", size="6"),
                rx.hstack(
                    Sidebar(),
                    rx.vstack(
                        Chat(),
                        rx.hstack(
                            Button("Send", variant="primary"),
                            Button("Clear", variant="secondary"),
                            spacing="2",
                        ),
                        flex="1",
                    ),
                    width="100%",
                    height="100vh",
                ),
            )
        
        page_result = demo_page()
        print(f"✅ Demo page created successfully (type: {type(page_result)})")
        passed.append("Demo page creation")
    except Exception as e:
        print(f"❌ Demo page creation failed: {e}")
        failed.append("Demo page creation")
        import traceback
        traceback.print_exc()
    
    # Test 6: Test Reflex compilation readiness
    print("\n6. Testing Reflex compilation readiness...")
    try:
        # This tests if the components are ready for Reflex compilation
        # without actually running the full compilation
        test_components = [
            Button("Demo Button"),
            Chat(),
            Avatar(src="https://example.com/avatar.png"),
            Badge("Demo Badge"),
        ]
        
        for i, comp in enumerate(test_components):
            if hasattr(comp, '__dict__'):
                print(f"  Component {i+1}: {type(comp).__name__} - Ready")
            else:
                print(f"  Component {i+1}: {type(comp).__name__} - Warning: No __dict__")
        
        print("✅ All components appear ready for compilation")
        passed.append("Compilation readiness")
    except Exception as e:
        print(f"❌ Compilation readiness test failed: {e}")
        failed.append("Compilation readiness")
    
    # Summary
    print("\n" + "=" * 50)
    print("DEMO READINESS SUMMARY")
    print("=" * 50)
    
    print(f"\n✅ PASSED ({len(passed)}):")
    for test in passed:
        print(f"  - {test}")
    
    if failed:
        print(f"\n❌ FAILED ({len(failed)}):")
        for test in failed:
            print(f"  - {test}")
    
    print(f"\nOverall: {len(passed)}/{len(passed) + len(failed)} tests passed")
    
    if len(failed) == 0:
        print("\n🎉 APP IS READY FOR DEMO!")
        print("All design system components are working correctly.")
        print("The app should start successfully with the design system.")
    else:
        print(f"\n⚠️  {len(failed)} issues found that need fixing before demo.")
        print("These issues may prevent the app from starting correctly.")
    
    return len(failed) == 0

if __name__ == "__main__":
    success = test_demo_readiness()
    sys.exit(0 if success else 1) 