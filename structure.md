reflex/
├── api/                           # FastAPI application
│   ├── endpoints/                 # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py               # Authentication endpoints (OAuth, JWT)
│   │   ├── surveys.py            # Survey generation & management
│   │   ├── chat.py               # Chat completion endpoints
│   │   └── admin.py              # Admin-only endpoints
│   ├── __init__.py
│   └── router.py                 # Main router configuration
│
├── core/                         # Core application code
│   ├── __init__.py
│   ├── config.py                 # Environment & app settings
│   └── security.py               # JWT & OAuth security
│
├── db/                          # Database configuration
│   ├── __init__.py
│   └── session.py               # SQLAlchemy base / Database session management
│
├── models/                      # SQLAlchemy models
│   ├── __init__.py
│   ├── user.py                  # User & OAuth accounts
│   ├── survey.py                # Survey & questions
│   ├── chat.py                  # Chat sessions & messages
│   └── subscription.py          # Subscription & billing
│
├── schemas/                     # Pydantic schemas
│   ├── __init__.py
│   ├── user.py                  # User request/response models
│   ├── survey.py                # Survey request/response models
│   ├── chat.py                  # Chat request/response models
│   └── subscription.py          # Subscription models
│
├── services/                    # Business logic
│   ├── __init__.py
│   ├── auth.py                  # Authentication service
│   ├── survey.py                # Survey generation service
│   ├── chat.py                  # Chat completion service
│   └── billing.py               # Subscription & billing service
│
├── utils/                       # Utility functions
│   ├── __init__.py
│   └── logging.py               # Logging configuration
│
├── tests/                       # Test files
│   ├── __init__.py
│   ├── conftest.py              # Test configuration
│   ├── test_api/                # API tests
│   └── test_services/           # Service tests
│
├── web-ui/                      # Streamlit frontend
│   ├── pages/                   # Streamlit pages
│   │   ├── __init__.py
│   │   ├── auth.py              # Authentication page
│   │   ├── survey.py            # Survey creation/management
│   │   ├── chat.py              # Chat interface
│   │   └── billing.py           # Subscription management
│   ├── components/              # Reusable UI components
│   │   ├── __init__.py
│   │   ├── header.py
│   │   ├── sidebar.py
│   │   └── forms.py
│   ├── utils/                   # Frontend utilities
│   │   ├── __init__.py
│   │   └── api.py               # API client
│   ├── __init__.py
│   ├── main.py                  # Streamlit entry point
│   └── requirements.txt         # Frontend dependencies
│
├── scripts/                     # Utility scripts
│   ├── helmize.sh              # Helm chart conversion
│   └── alembic/                 # Database migrations
│       ├── versions/
│       ├── env.py
│       └── script.py.mako
│
├── main.py                     # FastAPI application entry point
├── config.py                   # Application configuration
├── requirements.txt            # Backend dependencies
├── Dockerfile                  # API container definition
├── docker-compose.yml          # Multi-container setup
└── README.md                   # Project documentation
