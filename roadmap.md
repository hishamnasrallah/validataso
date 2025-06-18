# surveychat Web Application

## *Detailed Project Timeline*

| Version: | 0.5 |
| :---- | :---- |
| Date: | June 4, 2025 |
| Document Owner: | Kelsey |
| Document Reviewer: | Chelsea |

# Executive Summary

The surveychat Application aims to deliver a robust, user-friendly survey generation system that leverages AI-driven analytics and intuitive design to streamline data collection, analysis, and insights. The project is structured into three key phases, focusing on core functionality, user feedback, and final polish to ensure a seamless experience for end-users.

| Sprint 1 ✅ | Core Infrastructure & Initial Question Generation |
| ----- | ----- |
|  | ✅ Backend Development |
|  | Establish a scalable backend with APIs for survey creation, AI integration, and data management. Key features include a database for storing surveys, filters, and user settings. |
|  | ✅ AI Integration |
|  | Implement an AI-powered question generation engine that allows users to input natural language prompts to create surveys or modify questions. |
|  | ✅ Frontend Setup |
|  | Develop a foundational UI with tools for survey design, AI chat interfaces for question approval/rejection, and basic data visualization. |
|  | ✅ Testing & CI/CD |
|  | Set up automated testing pipelines and deployment workflows to ensure code quality and continuous integration. |
| **Sprint 2** 🚧 | Survey Creation & Basic Display |
|  | 🚧 Survey Management |
|  | This feature lets users view, edit, and share surveys, focusing on real-time data filtering and analysis. |
|  | 🚧 AI Analysis Engine |
|  | Introduce an AI-driven analytics module for generating insights from survey responses, including natural language summaries and visual metrics. |
|  | 🚧 Filtering & Customization |
|  | Improve the UI/UX for survey creation, results viewing, and data export (e.g., PDF, web view). |
|  | 🚧 User Experience Refinement |
|  | Users can apply manual or AI-suggested filters to survey data, with options to save and reuse filters. |
| **Sprint 3 ⏳** | User Acceptance Testing & Revision |
|  | ⏳ User Feedback Loop |
|  | Conduct live testing to gather insights on usability, performance, and feature gaps. |
|  | ⏳ Bug Fixes & Tech Debt |
|  | Address technical issues and refine the system based on user feedback. |
|  | ⏳ UI/UX Iterations |
|  | Update design elements and workflows to align with user needs and feedback. |
| **Sprint 4 ⏳** | Missed Features & Final Polish |
|  | ⏳ Missed Feature Integration |
|  | Implement any late requirement changes based on feedback from the development and testing cycles. |
|  | ⏳ Deployment Readiness |
|  | Ensure the system is production-ready with full test coverage, security measures, and performance optimization. |
|  | ⏳ Stakeholder Review |
|  | Conduct a final review of all components, including backend logic, frontend interfaces, and AI workflows, to ensure alignment with project goals. |

## Key Outcomes

By the end of Week 8, surveychat will deliver a fully operational survey generation platform ready for production deployment. This platform will feature AI-powered tools for automated question creation and response analysis, enabling users to gain insights more efficiently. It will also include a user-friendly interface that allows for intuitive survey design, seamless data visualization, and advanced filtering capabilities. Additionally, the system will be supported by robust testing and deployment pipelines, ensuring reliability and scalability. These outcomes reflect surveychat’s commitment to providing a polished, intelligent solution for modern survey needs.

## Collaboration & Timeline

Project collaboration will be structured to promote consistent communication and alignment across the team. Daily stand-up meetings and bi-weekly status reviews will provide regular checkpoints to monitor progress and address any roadblocks. The team will include a Product Manager to oversee planning and execution, Backend Engineers responsible for API and database development, UI/UX Designers focused on delivering a seamless user experience, Frontend Developers tasked with implementing the user interface, and DevOps/QA Engineers dedicated to ensuring reliable testing and deployment. This structured collaboration model is designed to keep development on track and responsive to evolving project needs.

## Roles & Responsibilities

| Product Manager | Overall project oversight, prioritization, and requirements gathering. |
| :---- | :---- |
| Backend Engineer | Backend development, API design, database management, and core logic. |
| UI/UX Designer | User interface design and usability testing. |
| Frontend Developer | UI implementation and integration with the backend. |
| DevOps/QA Engineer | Testing, Orchestration, CI/CD,  bug reporting, and quality assurance. |

## Communication Plan

The team will hold daily 30-minute stand-up meetings to ensure ongoing coordination and address any immediate issues. In addition, project status meetings will occur twice a week—on Tuesday mornings and Friday afternoons—with the latter including a product demo to showcase progress. This structured cadence ensures continuous alignment, accountability, and visibility across all project stakeholders.

# Sprint 1: Core Infrastructure & Initial Question Generation

## Week 1: Foundation & API Setup

1. Backend Engineer  
   1. Database Schema Design  
      1. ✔️ Alembic for migrations  
      2. ✔️ SQLAlchemy for ORM  
      3. ✔️ PostgreSQL for Data Layer in a container  
      4. ✔️ Define the database schema   
         1. ✔️ Surveys, questions, and responses.  
         2. ✔️ Users, collaborative sharing, and access  
         3. ✔️ Analysis and filters  
   2. ✔️ API Endpoint – Survey Creation  
      1. ✔️ Reflex.dev in a container  
      2. ✔️ Develop the core API endpoint for creating new surveys.   
   3. Initial Question Generation Logic  
      1. ✔️ Ollama and Deepseek-r1:8b local offline AI  
      2. Cloud AI (GPT/Grok/Claude/Gemini/Deepseek etc.)  
      3. OpenAI Compatible endpoints (Bring your AI)  
      4. ✔️ Implement the basic algorithm for generating questions based on a predefined template.   
   4. Basic Error Handling (Backend Engineer)  
      1. ✔️ Implement basic error handling for API requests.   
         1. ✔️ Retry, auto-revise, and take user feedback buttons (thumbs down)  
         2. ✔️ “Hang on while the AI works through this” type message in the FE  
         3. ✔️ The user should never see a “hard error” in red, a graceful failure design  
2. Front-End Developer  
   1. ✔️ Design System implementation in Reflex.dev  
      1. ✔️ Produce a Storybook of components and style using Reflex.dev in Python  
      2. Integrate with the DevOps/QA Engineer's e2e tests framework  
   2. Login Screen  
      1. Produce the final version of the login screen  
3. UI/UX Designer  
   1. Finalized Design System   
      1. Ready for FE storybook Implementation  
      2. Core design system locked for MVP  
   2. Initial screens  
      1. MVP Screens List finalized (Some details may be non-finalized, but we must know what screens are going to be in the application, if not all details)  
   3. Figma Prototype  
      1. Working prototype of Figma with animations to show the intended application behavior  
4. DevOps/QA Engineer  
   1. Unit Testing  
      1. Pytest is configured within a Docker container  
      2. Survey Creation API depends on this container; it must remain green  
   2. End-To-End (e2e) Testing   
      1. The playwright is implemented in a Docker container  
      2. Frontend relies on this container to begin testing via Docker Compose.  
   3. Property Testing   
      1. Hypothesis configured in a Docker container  
      2. The container must pass all validations for milestone tags (v0.01, v0.02, etc.).  
      3. The property testing container is not triggered on every startup ( resource-saving measure)  
   4. Development Environment  
      1. All infrastructure is containerized using Docker  
      2. Docker Compose orchestrates backend, frontend, database, and testing services.  
      3. Environment Variables and Secrets are managed using .env files and .env.example templates  
   5. CI/CD ( GitHub Actions )  
      1. Linting with ruff or flake8  
      2. Test suite runs with pytest and playwright  
      3. Docker images are built and validated for backend and frontend services  
      4. Static analysis ( Bandit ) and dependency scanning ( Safety ) added to the pipeline.  
   6. Infrastructure as code  
      1. Primary: Docker Compose  
      2. Optional: Provisioning using Terraform for cloud-based environments.  
   7. Git Standards  
      1. Git branching model is enforced across the team  
      2. Code review templates and commit conventions are included.  
      3. A semantic release setup is needed to automate changelog creation and tagging.  
   8. Observability  
      1. Initial integration of Prometheus, Loki, and the Grafana dashboard for CI/CD metrics and logs.  
   9. Runbooks  
      1. Initial documentation of DevOps workflows and failure recovery steps (e.g., test failures, broken deployments.  
5. Product Manager  
   1. User stories documentation  
      1. Produce user stories for all screens in the finalized list produced by Design.   
      2. Github Kanban Board  
      3. Each story is documented with screenshots of the Figma, a link to the Figma section, a description of the screenshot content, and links to the features it depends on

## Week 2: API Refinement & Testing

1. Backend Engineer  
   1. API Documentation  
      1. Create basic API documentation.   
   2. Question Generation Refinement  
      1. Improve the quality and variety of generated questions.   
   3. Initial Unit Tests  
      1. Write basic unit tests for the question generation logic.   
   4. Live Surveys  
      1. Ability to make a survey live for user question answering  
      2. Ability to pause or stop a survey  
      3. User ACL to share view/edit/comment ability with other validated accounts  
2. DevOps/QA Engineer  
   1. API Testing  
      1. 100% Unit Test Coverage of  Survey Creation API endpoints  
      2. 100% Unit Test Coverage of User and Sharing API endpoints  
      3. Working on property testing Docker container  
   2. FrontEnd Testing  
      1. Working end-to-end, the reflex frontend testing of login, registration, clicking a survey template, adding questions, removing, changing, and saving the survey.  
3. UI/UX Designer  
   1. Finalized Login screen  
      1. Locked with no further changes allowed until after MVP  
   2. Finalized Sharing Screens  
      1. Access controls to grant and modify user permissions  
   3. User settings  
      1. Profile  
      2. Change, add, or remove AI API Keys  
   4. Chat UI  
      1. Near-final feature set locked for ChatUI  
   5. Questions UI  
      1. Manually editing, removing, and adding questions  
      2. Types of questions  
      3. Survey Sections  
      4. Near-final feature set locked until user acceptance testing for MVP  
4. Product Manager  
   1. Finalize User Stories  
      1. All MVP screens and flows are documented   
   2. Sprint Planning   
      1. Features broken down into four sprints of 2 weeks  
      2. Feature dependencies are listed for each sprint   
5. Front-End Developer  
   1. User Settings View  
      1. Profile  
      2. Access controls and permissions  
      3. AI settings  
   2. Chat UI  
      1. Bring an API key  
      2. Connect to cloud AI or use OpenAI Compatible (dev ai)  
      3. Talk to produce a survey   
      4. Buttons in the chat to approve, reject, modify, etc.  
      5. Approve all button  
      6. Natural language approval, rejection, or modification by LLM  
      7. Survey context  or Question Context  ChatUIs (modify the entire survey or modify only one question)

# Sprint 2: Survey Creation & Basic Display

## Week 3: Basic Frontend Development

1. Backend Engineer  
   1. CI/CD Deployment pipeline  
      1. Live service git operations   
   2. Results viewing  
      1. Filtering based on natural language  
      2. Filtering based on UI controls   
      3. Suggested filters based on your data and what makes sense  
   3. Filter Engine  
      1. Filter responding users based on AI-determined criteria  
      2. Filter based on manual criteria  
      3. Display the common-sense natural language description produced by AI of the filter.  
      4. Save filters  
      5. Choose from various suggested or saved filters  
      6. Talk to the AI to edit the filters using natural language  
2. DevOps/QA Engineer  
   1. CI/CD Testing Infrastructure  
      1. Testing container builds and executing from all commits and branches  
      2. Github Actions handles pull request validation, including unit and e2e tests  
      3. Code quality checks via SAST ( Bandit ) and dependency scanning ( Safety ).  
   2. End-to-End Test Expansion  
      1. Working end-to-end, the reflex frontend testing of login, registration, clicking a survey template, adding questions, removing, changing, and saving the survey.  
      2. Updated Playwright tests cover all Sprint 1 features.  
   3. Manual Staging Deployment  
      1. Manual deployment tested on a VPS/Cloud environment  for development/staging preview  
      2. Test container and image delivery verified on the staging environment  
   4. Feature Flagging  
      1. Initial implementation of feature flags for toggling incomplete or risky features ( via customer or third-party tooling )  
3. UI/UX Designer  
   1. Review Sprint 1 Front End Implementations for acceptance   
4. Front-End Developer  
   1. Surveys Manipulation View  
      1. View, modify, and delete all created or shared surveys  
      2. Share survey  
   2. Question UI  
      1. Display questions and answers populated by AI  
      2. Allow manual editing of question data  
      3. Survey sections as tabs  
   3. Survey Answering  
      1. End users can view and answer surveys

## Week 4: Basic Frontend Development 

1. Backend Engineer  
   1. Analysis engine  
      1. Produce a basic data object in a format the AI can understand  
      2. Receive an analysis of this data from the AI  
      3. Display the data itself   
      4. Display the AI analysis of the data  
2. DevOps/QA Engineer  
   1. The fully automated deployment pipeline is functional and tested  
      1. Push to repo runs tests, if all pass, the branch is deployed  
3. UI/UX Designer  
   1. Revisions to the design as per feedback during the implementation of basic features in Sprint 1  
4. Front-End Developer  
   1. Settings bar  
      1. Retractable settings section   
      2. Far left of the screen with relevant drill-down menus   
   2. Results View  
      1. View total survey results with metrics  
      2. Share results live view with ACL permissions

# Sprint 3: Iteration and Refinement

## Week 5: Frontend Iterative Development

1. Backend Engineer  
   1. Bugfixes and iterative feedback from the Sprint 1 backlog  
2. DevOps/QA Engineer  
   1. Test Coverage Completion  
      1. Full Coverage Completion  
      2. Ensure green builds across all PR’s before merge  
   2. Load & Stress Testing  
      1. Initial load testing using Locust or similar tools to simulate concurrent survey creation and analysis.  
      2. Database and API performance under realistic traffic conditions measured  
   3. Observability  
      1. Grafana dashboards fully reflect CI/CD metrics, system logs, and API performance.  
      2. Alerts are configured for performance degradation or failure conditions  
   4. Canary Deployment ( Optional )  
      1. Test support for blue-green or canary deploy strategy to minimize production risk  
           
3. UI/UX Designer  
   1. Review and feedback of Sprint 2 feature implementation  
4. Front-End Developer  
   1. Filters View  
      1. Filter response answers via ChatUI or Manual UI  
      2. View metrics of the filtered responses  
      3. AI Suggested filters  
   2. Analysis View  
      1. AI produced report screen  
      2. Re-run analysis  
      3. Share static analysis as a web view or PDF

## Week 6: Soft Launch Preparation

1. Backend Engineer  
   1. Prepare the site for live user feedback  
      1. Google Analytics support  
   2. DevOps/QA Engineer  
      1. Logging and metrics collection  
      2. Finalization of Grafana logging and analytics for CI/CD and application logs  
      3. Pre-launch load test of features and database  
   3. UI/UX Designer  
      1. Website product landing page finalized for deployment   
   4. Front-End Developer  
      1. Final alignment against designs  
      2. Creation of a Product Landing Page website 

# Sprint 4: User Acceptance Testing and Revision

## Week 7: User Feedback & Core Feature Refinement

1. Backend Engineer  
   1. User analytics and metrics collection  
   2. Feedback from live testing  
   3. Bugfixes and tech debt resolution  
2. UI/UX Designer  
   1. Revisions as needed to Figma based on user feedback   
3. Front-End Developer  
   1. Fixes, bug test, e2e pipeline results  
4. DevOps/QA Engineer  
   1. Final Deployment Pipeline   
      1. After the tests had passed, the fully automated deployment pipeline was verified for push-to-prod.  
      2. Tagged version releases with semantic versioning.  
   2. Disaster Recovery   
      1. Backup and restore procedures are tested and documented.  
      2. Rollback plan validated via a staging environment.  
   3. Performance Monitoring   
      1. Real-time monitoring is active on staging and production.  
      2. Pre-Lunch review of all observability alerts and dashboards  
   4. Final QA/UAT Automation   
      1. Record and deliver automated test run logs for stakeholder sign-off  
      2. The final report on test metrics and quality assurance benchmarks was delivered.

## Week 8: Advanced Features & Polish

1. Backend Engineer  
   1. Changes as required based on user feedback  
2. UI/UX Designer  
   1. Review the implementation of the frontend for acceptance  
3. Front-End Developer  
   1. Final implementation review

