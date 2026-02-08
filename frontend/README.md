# Todo App Frontend

This is the frontend for the Todo Full-Stack Web Application built with Next.js 16+, TypeScript, and Tailwind CSS.

## Features

- User authentication (sign up, sign in, logout)
- Task management (create, read, update, delete, toggle completion)
- Responsive design for desktop and mobile
- JWT-based authentication with automatic token refresh
- Real-time UI updates
- Notifications system
- Reusable UI components

## Tech Stack

- **Framework**: Next.js 16+ (App Router)
- **Language**: JavaScript/TypeScript
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Authentication**: JWT tokens with automatic refresh
- **State Management**: React Hooks

## Project Structure

```
frontend/
├── src/
│   ├── app/                 # Next.js App Router pages
│   │   ├── layout.js        # Root layout
│   │   ├── page.js          # Home/Dashboard page
│   │   └── dashboard/
│   │       ├── page.js      # Dashboard page
│   │       └── tasks/
│   │           └── page.js  # Tasks page
│   ├── components/          # Reusable UI components
│   │   ├── auth/            # Authentication components
│   │   ├── TaskList/        # Task list component
│   │   ├── TaskItem/        # Individual task component
│   │   ├── TaskForm/        # Task form component
│   │   ├── TaskDetail/      # Task detail component
│   │   └── UI/              # Reusable UI components
│   ├── hooks/               # Custom React hooks
│   ├── services/            # API client and services
│   ├── contexts/            # React Context providers
│   ├── utils/               # Utility functions
│   └── styles/              # Global styles
├── public/                  # Static assets
├── package.json             # Dependencies and scripts
├── next.config.js           # Next.js configuration
├── tailwind.config.js       # Tailwind CSS configuration
├── postcss.config.js        # PostCSS configuration
└── tsconfig.json            # TypeScript configuration
```

## Setup

1. Install dependencies:
   ```bash
   npm install
   ```

2. Create a `.env.local` file in the root directory with the following:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

4. Visit `http://localhost:3000` in your browser.

## API Client

The application uses an API client located at `src/services/apiClient.js` that:

- Attaches JWT tokens to all requests in the Authorization header
- Handles automatic token refresh when access tokens expire
- Gracefully handles API errors and unauthorized responses
- Implements request/response interceptors for common functionality

## Authentication

Authentication is handled through JWT tokens:

- Tokens are stored in localStorage (note: for production, consider more secure storage)
- The API client automatically attaches tokens to requests
- Token refresh happens automatically when access tokens expire
- Protected routes check for valid tokens before allowing access

## Components

### Authentication Components
- `SignUpForm`: Handles user registration
- `SignInForm`: Handles user login
- `ProtectedRoute`: Wrapper for routes requiring authentication

### Task Components
- `TaskList`: Displays all tasks for the authenticated user
- `TaskItem`: Individual task with status and actions
- `TaskForm`: For creating and editing tasks
- `TaskDetail`: For viewing task details

### UI Components
- `Button`: Reusable button component with variants
- `Input`: Styled input component with validation
- `Modal`: Overlay modal component
- `Notification`: Toast notification system

## Hooks

- `useTasks`: Manages task state and API calls
- `useNotification`: Provides access to the notification system
- `useAuth`: Handles authentication state (to be implemented)

## Environment Variables

- `NEXT_PUBLIC_API_URL`: The URL of the backend API (prefixed with NEXT_PUBLIC_ to make it available in the browser)

## Available Scripts

- `npm run dev`: Starts the development server
- `npm run build`: Builds the application for production
- `npm run start`: Starts the production server
- `npm run lint`: Runs ESLint to check for code issues

## Testing

To run tests:
```bash
npm test
```

## Deployment

The application is ready for deployment to platforms like Vercel, Netlify, or any other hosting service that supports Next.js applications.

## Security Considerations

- JWT tokens are stored in localStorage (for production, consider HttpOnly cookies)
- API requests include proper authentication headers
- Input validation is performed on forms
- CSRF protection is handled by the framework