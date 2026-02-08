# Quickstart Guide: Todo Full-Stack Web Application – Frontend

## Overview
This guide provides instructions for setting up and running the frontend application locally.

## Prerequisites
- Node.js (version 18 or higher)
- npm or yarn package manager
- Access to the backend API (with JWT authentication enabled)
- BETTER_AUTH_SECRET environment variable from the backend

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the root of the frontend directory with the following content:

```env
NEXT_PUBLIC_API_BASE_URL=<backend-api-base-url>
BETTER_AUTH_URL=<better-auth-url>
BETTER_AUTH_SECRET=<your-better-auth-secret>
```

Replace the values with your actual backend API URL and Better Auth configuration.

### 4. Run the Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`.

## Folder Structure
```
frontend/
├── public/
├── src/
│   ├── app/                 # Next.js App Router pages
│   ├── components/          # Reusable UI components
│   ├── services/            # API client and authentication
│   ├── hooks/               # Custom React hooks
│   ├── contexts/            # React contexts
│   ├── utils/               # Utility functions
│   └── styles/              # Global styles
├── tests/
├── .env.example
├── next.config.js
├── package.json
└── tsconfig.json
```

## Key Features

### Authentication
- User registration and login via Better Auth
- Automatic JWT token management
- Protected routes that redirect unauthenticated users

### Task Management
- Create, read, update, and delete tasks
- Toggle task completion status
- Real-time UI updates reflecting backend changes

### Responsive Design
- Mobile-first responsive layout
- Works on desktop, tablet, and mobile devices
- Adaptive UI components

## API Integration
The frontend communicates with the backend via RESTful API endpoints:
- Authentication: `/api/auth/*`
- Tasks: `/api/tasks/*`

All authenticated requests automatically include the JWT token in the Authorization header.

## Running Tests
```bash
npm test
# or
yarn test
```

For end-to-end tests:
```bash
npm run test:e2e
# or
yarn test:e2e
```

## Building for Production
```bash
npm run build
# or
yarn build
```

Then run the production server:
```bash
npm start
# or
yarn start
```

## Troubleshooting

### Common Issues
1. **Authentication fails**: Ensure the `BETTER_AUTH_SECRET` matches the backend
2. **API requests fail**: Verify the `NEXT_PUBLIC_API_BASE_URL` points to the correct backend
3. **JWT token not included**: Check that authentication is properly initialized

### Environment Variables
- `NEXT_PUBLIC_API_BASE_URL`: Base URL of the backend API
- `BETTER_AUTH_URL`: URL of the Better Auth service
- `BETTER_AUTH_SECRET`: Secret key shared with the backend for JWT signing