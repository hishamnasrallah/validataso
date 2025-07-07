"""Test design system imports and basic functionality."""

import sys
import os
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root / "reflex"))

def test_basic_imports():
    """Test that all design system components can be imported."""
    print("🔍 Testing Design System Imports...")
    
    try:
        print("Testing Button import...")
        from surveychat_app.components.design_system.button import Button, ButtonSize, ButtonVariant
        print("✅ Button import successful")
        
        print("Testing Chat import...")
        from surveychat_app.components.design_system.chat import Chat, get_chat_message
        print("✅ Chat import successful")
        
        print("Testing Sidebar import...")
        from surveychat_app.components.design_system.sidebar import Sidebar
        print("✅ Sidebar import successful")
        
        print("Testing Avatar import...")
        from surveychat_app.components.design_system.avatar import Avatar
        print("✅ Avatar import successful")
        
        print("Testing Badge import...")
        from surveychat_app.components.design_system.badge import Badge
        print("✅ Badge import successful")
        
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_component_instantiation():
    """Test that components can be instantiated."""
    print("\n🔍 Testing Component Instantiation...")
    
    try:
        from surveychat_app.components.design_system.button import Button
        from surveychat_app.components.design_system.chat import Chat
        from surveychat_app.components.design_system.sidebar import Sidebar
        from surveychat_app.components.design_system.avatar import Avatar
        from surveychat_app.components.design_system.badge import Badge
        
        print("Creating Button...")
        button = Button("Test")
        print("✅ Button creation successful")
        
        print("Creating Chat...")
        chat = Chat()
        print("✅ Chat creation successful")
        
        print("Creating Sidebar...")
        sidebar = Sidebar()
        print("✅ Sidebar creation successful")
        
        print("Creating Avatar...")
        avatar = Avatar()
        print("✅ Avatar creation successful")
        
        print("Creating Badge...")
        badge = Badge("Test")
        print("✅ Badge creation successful")
        
        return True
    except Exception as e:
        print(f"❌ Component instantiation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_app_import():
    """Test that the main app can be imported."""
    print("\n🔍 Testing App Import...")
    
    try:
        print("Importing main app...")
        from surveychat_app.surveychat_app import app
        print(f"App type: {type(app)}")
        print(f"App dir: {[attr for attr in dir(app) if not attr.startswith('_')]}")
        print("✅ App import successful")
        return True, app
    except Exception as e:
        print(f"❌ App import failed: {e}")
        import traceback
        traceback.print_exc()
        return False, None

def test_reflex_integration():
    """Test that reflex integration works."""
    print("\n🔍 Testing Reflex Integration...")
    
    try:
        import reflex as rx
        print("✅ Reflex import successful")
        
        from surveychat_app.components.design_system.button import Button
        
        print("Creating simple page with Button...")
        def test_page():
            return rx.box(
                Button("Test Button"),
                rx.text("Hello World")
            )
        
        page_result = test_page()
        print(f"Page result type: {type(page_result)}")
        print("✅ Simple page creation successful")
        
        return True
    except Exception as e:
        print(f"❌ Reflex integration failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_style_compilation():
    """Test style compilation issues."""
    print("\n🔍 Testing Style Compilation...")
    
    try:
        import reflex as rx
        from surveychat_app.components.design_system.button import Button
        
        print("Testing button with different variants...")
        button1 = Button("Primary", variant="primary")
        button2 = Button("Secondary", variant="secondary")
        
        print("Testing button with custom styles...")
        button3 = Button("Styled", style={"margin": "10px"})
        
        print("Testing button with class name...")
        button4 = Button("Custom", class_name="custom-btn")
        
        print("✅ Style compilation successful")
        return True
    except Exception as e:
        print(f"❌ Style compilation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("🚀 Design System Import & Compilation Tests")
    print("=" * 60)
    
    tests = [
        ("Basic Imports", test_basic_imports),
        ("Component Instantiation", test_component_instantiation),
        ("App Import", lambda: test_app_import()[0]),
        ("Reflex Integration", test_reflex_integration),
        ("Style Compilation", test_style_compilation),
    ]
    
    passed = 0
    failed = 0
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} PASSED")
            else:
                failed += 1
                print(f"❌ {test_name} FAILED")
        except Exception as e:
            failed += 1
            print(f"❌ {test_name} FAILED: {e}")
    
    print(f"\n{'='*60}")
    print(f"FINAL RESULTS: {passed} passed, {failed} failed")
    
    if failed > 0:
        print("\n⚠️  Issues found with design system!")
        print("These need to be fixed before the app can start.")
    else:
        print("\n✅ All design system tests passed!")
        print("The issue might be elsewhere in the app.")
    
    return failed == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 