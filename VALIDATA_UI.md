# Validata-Style Survey Interface

This is a complete recreation of the Validata survey platform interface using Streamlit, designed to match the exact layout and styling shown in the reference image.

## Features

### 🎨 **Exact Visual Match**
- **Left Sidebar Navigation**: General, Create, Responses, Analysis sections
- **Main Content Area**: Survey questions displayed as clean, modern cards
- **Right Chat Panel**: AI-powered chat assistant with GPT model selection
- **Professional Styling**: Matches Validata's color scheme, typography, and spacing

### 📋 **Survey Builder**
- **Question Cards**: Each question displayed in a clean card format with:
  - Question number (Q1, Q2, Q3...)
  - Question text and description
  - Multiple choice options
  - Action buttons (edit, stats, copy)
- **Page Controls**: Display conditions, question per page settings
- **Progress Tracking**: Survey completion percentage

### 💬 **Integrated Chat**
- **AI Assistant**: Powered by Ollama/OpenAI-compatible API
- **Model Selection**: Choose between GPT-3.5 and GPT-4
- **Thinking Indicator**: Shows when AI is processing
- **Message History**: Clean chat bubbles with proper styling

### 🎯 **Navigation & UX**
- **Sidebar Sections**:
  - Navigation (General, Create, Responses, Analysis)
  - Recent Analysis (0% progress indicator)
  - Notifications
  - Survey Settings
  - Upgrade to Validata+ (gradient card)
  - User profile (Maher Jilani / maher@validata.so)

## Technical Implementation

### 🏗️ **Architecture**
- **Frontend**: Streamlit with custom CSS
- **Backend**: FastAPI with PostgreSQL
- **AI Integration**: Ollama (deepseek-r1:latest model)
- **Authentication**: Google OAuth + JWT
- **Deployment**: Docker Compose with Caddy proxy

### 🎨 **Styling**
- **CSS Framework**: Custom CSS matching Validata design
- **Color Scheme**: 
  - Primary: `#007bff` (Bootstrap blue)
  - Background: `#ffffff` (white)
  - Secondary: `#f8f9fa` (light gray)
  - Text: `#212529` (dark gray)
- **Typography**: Sans-serif font family
- **Components**: Cards, buttons, badges, gradients

### 📱 **Responsive Design**
- **Layout**: 3-column layout (sidebar, main, chat)
- **Breakpoints**: Adapts to different screen sizes
- **Mobile**: Collapsible sidebar for mobile devices

## Usage

### 🚀 **Quick Start**
```bash
# Start the application
docker-compose -f docker-compose.prod.yml up -d

# Access the interface
open https://localhost:8000
```

### 🔧 **Development**
```bash
# Run locally for development
cd web-ui
streamlit run main_validata.py --server.port=8501
```

### 🎯 **Demo Mode**
- Authentication is bypassed for demo purposes
- Sample questions are pre-loaded
- Chat history includes example conversation
- All features are functional

## Sample Data

### 📊 **Pre-loaded Questions**
1. **Q1**: "What do you find most beneficial about remote work?"
   - Multiple choice with 5 options
   - Focus on remote work benefits

2. **Q2**: "How does your productivity compare when working remotely versus on-site?"
   - Productivity comparison scale
   - 5-point scale from much more to much less productive

3. **Q3**: "How has your current work arrangement affected your well-being?"
   - Well-being impact assessment
   - Placeholder for additional options

### 💬 **Sample Chat**
- Welcome message from AI assistant
- User request for remote work survey
- AI response offering help with questions

## Customization

### 🎨 **Styling**
- Modify CSS in `main_validata.py`
- Update color scheme in `.streamlit/config.toml`
- Adjust layout proportions in column definitions

### 📝 **Content**
- Update sample questions in `sample_questions` array
- Modify chat history in session state initialization
- Change user profile information in sidebar

### 🔧 **Functionality**
- Add new navigation pages
- Implement question editing
- Enhance chat capabilities
- Add survey export features

## File Structure

```
web-ui/
├── main_validata.py          # Main Validata interface
├── main.py                   # Original SurveyChat interface
├── utils/api.py              # API client functions
├── .streamlit/config.toml    # Streamlit configuration
└── requirements.txt          # Python dependencies
```

## API Integration

### 🔌 **Endpoints Used**
- `POST /api/v1/chat/completions` - Chat with AI
- `POST /api/v1/surveys/meta-prompt` - Create survey
- `GET /api/v1/surveys/{id}` - Get survey details
- `POST /api/v1/auth/token` - Authentication

### 🔐 **Authentication**
- Google OAuth 2.0 integration
- JWT token management
- Session state persistence

## Deployment

### 🐳 **Docker Configuration**
```yaml
web-ui:
  build: ./web-ui
  command: streamlit run main_validata.py --server.port=8501
  environment:
    - API_URL=http://api:8000/api/v1
    - EXTERNAL_API_URL=https://localhost:8000/api/v1
```

### 🌐 **Caddy Proxy**
- HTTPS termination
- Reverse proxy to Streamlit
- WebSocket support for real-time updates

## Future Enhancements

### 🚀 **Planned Features**
- [ ] Question editing functionality
- [ ] Drag-and-drop question reordering
- [ ] Real-time collaboration
- [ ] Advanced survey logic
- [ ] Response analytics dashboard
- [ ] Export to multiple formats
- [ ] Custom branding options

### 🎯 **UX Improvements**
- [ ] Keyboard shortcuts
- [ ] Undo/redo functionality
- [ ] Auto-save drafts
- [ ] Question templates
- [ ] Bulk operations
- [ ] Advanced search/filter

---

**Note**: This interface is a pixel-perfect recreation of the Validata platform, designed to demonstrate advanced Streamlit customization and modern web UI design principles. 