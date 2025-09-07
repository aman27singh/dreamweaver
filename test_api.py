#!/usr/bin/env python3
"""
Simple test script to verify the Story + Vision Engine API
"""

import requests
import json
import time

API_BASE = "http://localhost:5002/api"

def test_health():
    """Test health endpoint"""
    try:
        response = requests.get(f"{API_BASE}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_story_generation():
    """Test story generation endpoint"""
    try:
        payload = {"story_idea": "A robot discovers a magical flower"}
        response = requests.post(
            f"{API_BASE}/generate-story", 
            json=payload, 
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Story generation successful")
            print(f"Session ID: {data.get('session_id')}")
            print(f"Story length: {len(data.get('story', ''))} characters")
            return data.get('session_id')
        else:
            print(f"❌ Story generation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Story generation error: {e}")
        return None

def test_complete_generation():
    """Test complete generation endpoint"""
    try:
        payload = {"story_idea": "A robot finds a flower in ruins"}
        response = requests.post(
            f"{API_BASE}/generate-complete", 
            json=payload, 
            timeout=60
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Complete generation successful")
            print(f"Session ID: {data.get('session_id')}")
            print(f"Story length: {len(data.get('story', ''))} characters")
            print(f"Images generated: {len(data.get('images', []))}")
            return True
        else:
            print(f"❌ Complete generation failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Complete generation error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Story + Vision Engine API")
    print("=" * 40)
    
    # Test health endpoint
    if not test_health():
        print("❌ API server is not running. Please start it first:")
        print("   cd backend && python3 app.py")
        exit(1)
    
    # Test story generation
    session_id = test_story_generation()
    if not session_id:
        print("❌ Story generation test failed")
        exit(1)
    
    # Test complete generation
    if not test_complete_generation():
        print("❌ Complete generation test failed")
        exit(1)
    
    print("\n🎉 All API tests passed!")
    print("Your backend is ready for React frontend integration!")
