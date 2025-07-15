import os
from typing import Dict, Any

# Base configuration for Playwright
PLAYWRIGHT_CONFIG: Dict[str, Any] = {
    # Default timeout for actions
    "timeout": 30000,
    
    # Test timeout
    "test_timeout": 60000,
    
    # Base URL
    "base_url": os.getenv("BASE_URL", "http://137.184.43.233:8000"),
    
    # Screenshot options
    "screenshot": {
        "mode": "only-on-failure",
        "full_page": True
    },
    
    # Video options
    "video": {
        "mode": "retain-on-failure",
        "size": {
            "width": 1280,
            "height": 720
        }
    },
    
    # Trace options
    "trace": {
        "mode": "retain-on-failure",
        "screenshots": True,
        "snapshots": True,
        "sources": True
    },
    
    # Browser launch options
    "launch_options": {
        "headless": True,  # Default to headless
        "args": [
            "--disable-dev-shm-usage",
            "--no-sandbox",
            "--disable-setuid-sandbox",
            "--disable-gpu"
        ]
    },
    
    # Context options
    "context_options": {
        "viewport": {
            "width": 1280,
            "height": 720
        },
        "ignore_https_errors": True,
        "locale": "en-US",
        "timezone": "America/New_York",
        "permissions": ["clipboard-read", "clipboard-write"],
        "color_scheme": "light",
        "reduced_motion": "reduce"
    },
    
    # Browser contexts
    "browsers": ["chromium"],  # Can add "firefox", "webkit"
    
    # Retry configuration
    "retries": 2,
    
    # Parallel workers
    "workers": 4,
    
    # Output directory
    "output_dir": "./test-results",
    
    # Screenshots directory
    "screenshots_dir": "./screenshots",
    
    # Global test annotations
    "annotations": {
        "type": "e2e",
        "milestone": "1",
        "feature": "ai-survey-creation"
    }
}

# Headed mode configuration (for demos)
HEADED_CONFIG = {
    **PLAYWRIGHT_CONFIG,
    "launch_options": {
        **PLAYWRIGHT_CONFIG["launch_options"],
        "headless": False,
        "slow_mo": 500,
        "devtools": False
    },
    "video": {
        "mode": "on",
        "size": {
            "width": 1920,
            "height": 1080
        }
    },
    "screenshot": {
        "mode": "on",
        "full_page": True
    }
}

# Demo mode configuration
DEMO_CONFIG = {
    **HEADED_CONFIG,
    "launch_options": {
        **HEADED_CONFIG["launch_options"],
        "slow_mo": 1000,
        "devtools": True
    },
    "context_options": {
        **HEADED_CONFIG["context_options"],
        "record_video": {
            "dir": "./demo-videos",
            "size": {
                "width": 1920,
                "height": 1080
            }
        }
    },
    "workers": 1,  # Single worker for demos
    "retries": 0   # No retries for demos
}

# Mobile configuration
MOBILE_CONFIG = {
    **PLAYWRIGHT_CONFIG,
    "context_options": {
        **PLAYWRIGHT_CONFIG["context_options"],
        "viewport": {
            "width": 375,
            "height": 812
        },
        "user_agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_2 like Mac OS X) AppleWebKit/605.1.15",
        "has_touch": True,
        "is_mobile": True
    }
}

# Performance testing configuration
PERFORMANCE_CONFIG = {
    **PLAYWRIGHT_CONFIG,
    "timeout": 60000,
    "test_timeout": 120000,
    "context_options": {
        **PLAYWRIGHT_CONFIG["context_options"],
        "record_har": {
            "path": "./har-files/",
            "mode": "full"
        },
        "record_video": {
            "dir": "./perf-videos"
        }
    }
}

def get_config(mode: str = "default") -> Dict[str, Any]:
    """Get configuration based on mode"""
    configs = {
        "default": PLAYWRIGHT_CONFIG,
        "headed": HEADED_CONFIG,
        "demo": DEMO_CONFIG,
        "mobile": MOBILE_CONFIG,
        "performance": PERFORMANCE_CONFIG
    }
    return configs.get(mode, PLAYWRIGHT_CONFIG) 