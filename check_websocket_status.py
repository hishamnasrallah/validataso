#!/usr/bin/env python3
import requests
import json
from urllib3.exceptions import InsecureRequestWarning
import urllib3

urllib3.disable_warnings(InsecureRequestWarning)

def check_status():
    print("🔍 WebSocket Fix Status Check")
    print("=" * 50)
    
    # Check main endpoints
    endpoints = [
        ("https://localhost:8000/", "Frontend (HTTPS via Caddy)"),
        ("http://localhost:3000/", "Frontend (Direct HTTP)"),
        ("http://localhost:8001/liveness", "Backend API Health"),
    ]
    
    all_good = True
    for url, description in endpoints:
        try:
            response = requests.get(url, verify=False, timeout=5)
            if response.status_code == 200:
                print(f"✅ {description}: OK ({response.status_code})")
            else:
                print(f"⚠️ {description}: {response.status_code}")
                all_good = False
        except Exception as e:
            print(f"❌ {description}: ERROR - {str(e)}")
            all_good = False
    
    print("\n📋 Next Steps:")
    if all_good:
        print("✅ All HTTP endpoints working!")
        print("🌐 Open https://localhost:8000 in your browser")
        print("🔧 Check browser console for WebSocket fix messages")
        print("📡 Monitor Network tab for WebSocket connections")
    else:
        print("⚠️ Some endpoints have issues - check Docker containers")
        print("🔄 Try: docker-compose restart")
    
    print("\n🎯 What to Look For in Browser:")
    print("   • Console message: '🚀 WebSocket fix script loaded'")
    print("   • Console message: '🔧 Fixed WebSocket URL'")
    print("   • Network tab: WebSocket to wss://localhost:8000/_event")
    print("   • No '403 Forbidden' or connection errors")

if __name__ == "__main__":
    check_status() 