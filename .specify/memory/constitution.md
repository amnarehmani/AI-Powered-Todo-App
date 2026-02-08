<!-- 
SYNC IMPACT REPORT:
Version change: 1.0.0 → 1.1.0
Modified principles: Added 4 new principles based on specs
Added sections: Frontend Web Application & API Client, Backend REST API, Authentication & Security, Persistence & Data Integrity
Removed sections: None
Templates requiring updates: .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md (⚠ pending)
Follow-up TODOs: None
-->
# Todo Full-Stack Web Application Constitution

## Core Principles

### Usability
<!-- Frontend Web Application & API Client -->
Intuitive and responsive UI for multi-device access; All UI elements must be fully responsive across desktop and mobile; Components and API client logic should be reusable and maintainable.

### Security
<!-- Frontend Web Application & API Client, Authentication & Security -->
All API requests must include JWT tokens and handle errors gracefully; JWT validation must be enforced for all requests; No cross-user data exposure allowed; Frontend must attach JWT token to all API requests; Backend rejects requests without valid token.

### Accuracy
<!-- Frontend Web Application & API Client -->
UI reflects backend state precisely (task list, status, updates); Task data displays accurately and updates dynamically in the UI; API returns only tasks belonging to authenticated user; Data persists correctly for each user.

### Reliability
<!-- Backend REST API -->
Endpoints must always return accurate task data; Design API to handle multiple users concurrently; Clean separation of route handlers, services, and ORM models; All CRUD operations work securely with JWT authentication.

### Scalability
<!-- Backend REST API, Persistence, Data Integrity & Deployment -->
Design API to handle multiple concurrent users; DB supports multiple concurrent users; Task ownership enforced at database and API levels; SQLModel ORM with Neon Serverless PostgreSQL backend.

### Data Integrity
<!-- Persistence, Data Integrity & Deployment -->
All tasks persist reliably in DB; Backend enforces correct task ownership; No cross-user data leaks; Database: Neon Serverless PostgreSQL with SQLModel ORM.

## Frontend Web Application & API Client

Frontend built using Next.js 16+ with App Router; API client integrates JWT authentication for every request; All UI elements fully responsive across desktop and mobile; Task data displays accurately and updates dynamically in the UI; Errors and unauthorized API responses handled with proper messages; Implement all 5 basic-level features: list, create, read, update, delete tasks, toggle completion; Frontend communicates only via RESTful API; no direct DB calls; JWT token retrieved from Better Auth session and attached in Authorization header; Shared secret (BETTER_AUTH_SECRET) provided via environment variable; Code must follow clean component architecture (React + Next.js conventions); Users can sign up/sign in and see only their tasks; API requests include JWT tokens and return correct data; UI updates in real-time with backend changes; Fully responsive design verified on desktop and mobile; No unauthorized data leaks or task inconsistencies.

## Backend REST API

Backend implemented with Python FastAPI; CRUD endpoints for tasks: GET, POST, PUT, DELETE, PATCH; Middleware verifies JWT tokens and extracts user info; All queries filtered by authenticated user ID; Consistent error responses for invalid requests; No direct database access from frontend; all operations through API; JWT token verification must use BETTER_AUTH_SECRET environment variable; Task ownership strictly enforced; API returns only tasks belonging to authenticated user; 401 Unauthorized returned for invalid/missing tokens; Backend passes automated tests for all endpoints.

## Authentication & Security

Better Auth used for frontend authentication; JWT token generated on login and included in every API request; Shared secret (BETTER_AUTH_SECRET) stored as environment variable; Tokens include user ID, email, and expiry info; Token expiry handled automatically (e.g., 7 days); Stateless auth: backend validates JWT without external calls; Token integrity: JWT tokens securely issued and verified; Reliability: login/signup always succeeds when credentials are correct; User isolation: each user sees only their own data; No cross-user data exposure allowed; Tokens cannot be stored in insecure places (e.g., localStorage without security); Users can sign up/sign in securely; JWT tokens verified correctly on all requests; Expired or invalid tokens trigger 401 Unauthorized; User isolation fully enforced across frontend and backend.

## Persistence, Data Integrity & Deployment

Database: Neon Serverless PostgreSQL; ORM: SQLModel; Migration scripts included for schema setup; Environment variables for secrets, DB credentials, and JWT; Frontend and backend integrated with environment config; Task ownership enforced at database and API levels; No direct DB access from frontend; Deployment scripts/config must support full app start with env variables; Data persists correctly for each user; No cross-user data leaks; App deployable end-to-end with environment variables; Fully functional with frontend, backend, auth, and DB integrated.

## Development Workflow

Clean separation of concerns between frontend, backend, and authentication layers; All components must be testable and maintainable; Environment variables must be used for all sensitive information; Proper error handling and user feedback mechanisms required; Code follows established patterns and conventions for the respective technologies (Next.js, FastAPI, SQLModel); Automated testing required for all critical functionality; Proper documentation for all API endpoints and component interfaces.

## Governance

This constitution supersedes all other development practices for the Todo Full-Stack Web Application project. All code changes must comply with these principles. Amendments to this constitution require explicit documentation, team approval, and a migration plan for existing code. All pull requests and code reviews must verify compliance with these principles. Complexity must be justified with clear benefits. Use project documentation for runtime development guidance.

**Version**: 1.1.0 | **Ratified**: 2026-01-27 | **Last Amended**: 2026-01-27