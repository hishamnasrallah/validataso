# Advanced AI Generation System

## Overview

The Advanced AI Generation System replaces the previous fallback-based approach with a robust, multi-strategy AI-powered survey question generation system that includes:

- **Meta Prompt API Integration** - Uses dedicated API routes for survey creation
- **Retry Mechanisms** - Multiple generation strategies with automatic fallback
- **Approval Workflow** - Questions appear in chat for user approval before being added to survey builder
- **UI Sync Tracking** - Proper background processing with UI refresh coordination
- **Comprehensive Testing** - Full unit test coverage for all components

## Key Features

### 🎯 Meta Prompt Creation
- Creates survey blueprints using `POST /api/v1/surveys/meta-prompt`
- Tracks user intent and survey context
- Provides foundation for question generation

### 🔄 Multi-Strategy Generation
The system tries 5 different AI generation strategies in order:

1. **Structured JSON** - Highly structured prompt with specific question type requirements
2. **Conversational** - Natural, friendly approach to question design
3. **Step-by-Step** - Logical, methodical question development
4. **Example-Based** - Uses concrete examples to guide AI generation
5. **Simple Prompt** - Fallback to basic prompt structure

### ✅ Quality Validation
- Validates question text (minimum 5 characters)
- Normalizes question types to valid options
- Applies defaults for rating questions (1-5 scale)
- Converts invalid multiple choice to text questions
- Generates unique IDs for each question

### 👍 Approval Workflow
- Questions appear as individual chat messages
- User can approve/reject each question individually
- Batch approval/rejection options available
- Only approved questions populate the survey builder
- Rejected questions trigger retry offers

### 📊 Real-Time Status Tracking
- Live status updates during generation process
- Progress tracking across retry attempts
- Strategy identification and logging
- UI sync coordination for background processing

## API Integration

### Meta Prompt Route
```python
POST /api/v1/surveys/meta-prompt
{
    "meta_prompt": "User wants survey about customer satisfaction",
    "topic": "customer satisfaction", 
    "user_intent": "create survey about customer satisfaction"
}
```

### Question Generation Routes
The system leverages existing question addition routes after approval:
```python
POST /api/v1/surveys/{survey_id}/questions
```

## Implementation Details

### State Management
New state variables added to `AppState`:

```python
# Advanced AI Generation System
survey_meta_prompt_id: str = ""
generation_retry_count: int = 0
max_generation_retries: int = 5
generation_strategies: List[str] = [...]
current_generation_strategy: str = ""
generation_status: str = "idle"
pending_questions_batch: List[Question] = []
approved_questions_count: int = 0
rejected_questions_count: int = 0

# UI Sync and Status Tracking
ui_sync_id: str = ""
background_task_status: Dict[str, str] = {}
status_updates: List[str] = []
```

### Key Methods

#### Core Generation
- `start_advanced_survey_generation(topic, user_input)` - Entry point
- `generate_questions_with_retries(topic, user_input)` - Multi-strategy generation
- `_generate_with_strategy(topic, strategy)` - Single strategy execution
- `_create_strategy_prompt(topic, strategy)` - Strategy-specific prompts

#### Validation & Processing
- `_validate_generated_questions(questions, topic)` - Quality validation
- `_present_questions_for_approval(questions, topic)` - Approval UI
- `_format_question_for_approval(question, number)` - Format for display

#### Workflow Management
- `approve_question_batch(batch_id)` - Batch approval
- `reject_question_batch(batch_id)` - Batch rejection with retry offer
- `add_status_update(message)` - Real-time status tracking

### Error Handling
- Each strategy failure is logged and the next strategy attempted
- After all strategies fail, system offers retry with different approaches
- UI remains responsive with proper error messaging
- Background processing errors trigger UI refresh

## Usage Flow

1. **Detection**: User types "make survey about pizza"
2. **Meta Creation**: System creates meta prompt via API
3. **Generation**: Attempts each strategy until successful
4. **Validation**: Validates and filters generated questions
5. **Presentation**: Questions appear in chat for approval
6. **Approval**: User approves/rejects individual questions
7. **Population**: Approved questions populate survey builder
8. **Completion**: Survey ready for further customization

## Testing

Comprehensive test coverage includes:

### Unit Tests (`test_ai_question_generation.py`)
- ✅ 23 tests covering all core functionality
- Question parsing and validation
- Strategy prompt generation
- Error handling and edge cases
- Unicode and special character support

### Integration Verification
- API route integration (mocked)
- State management validation
- UI sync coordination
- Background processing flow

## Benefits

### For Users
- **No Fallbacks** - Always uses AI generation, never generic questions
- **Quality Control** - Review and approve each question individually
- **Flexibility** - Can reject and retry with different approaches
- **Transparency** - See generation progress and strategy used

### For Developers
- **Robust Architecture** - Multiple fallback strategies ensure success
- **Testable Components** - Each part independently testable
- **Extensible Design** - Easy to add new generation strategies
- **Proper Error Handling** - Graceful degradation and recovery

### For System Reliability
- **No Single Points of Failure** - Multiple strategies prevent total failure
- **UI Responsiveness** - Background processing with proper UI updates
- **State Consistency** - Proper state management and sync tracking
- **Comprehensive Logging** - Full audit trail of generation process

## Migration from Old System

The system maintains backward compatibility while providing enhanced functionality:

- `process_survey_generation()` now calls `start_advanced_survey_generation()`
- Existing question parsing and validation code is reused
- Survey builder integration remains unchanged
- Chat interface enhanced with approval UI

## Future Enhancements

Potential improvements:
- Custom strategy creation by users
- Question template library integration
- A/B testing of different strategies
- Machine learning optimization of strategy selection
- Real-time collaboration on question approval 