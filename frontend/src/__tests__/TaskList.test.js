// frontend/src/__tests__/TaskList.test.js
import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import { MemoryRouter } from 'react-router-dom';
import TaskList from '../components/TaskList/TaskList';

// Mock the useTasks hook
jest.mock('../hooks/useTasks', () => ({
  useTasks: jest.fn(() => ({
    tasks: [
      {
        id: '1',
        title: 'Test Task',
        description: 'Test Description',
        completed: false,
        created_at: '2023-01-01T00:00:00Z',
        updated_at: '2023-01-01T00:00:00Z'
      }
    ],
    loading: false,
    error: null,
    createTask: jest.fn(),
    updateTask: jest.fn(),
    deleteTask: jest.fn(),
    toggleTaskCompletion: jest.fn()
  }))
}));

describe('TaskList Component', () => {
  const userId = 'test-user-id';

  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('renders task list with tasks', async () => {
    render(
      <MemoryRouter>
        <TaskList userId={userId} />
      </MemoryRouter>
    );

    // Check if the heading is rendered
    expect(screen.getByText('Your Tasks')).toBeInTheDocument();

    // Check if the task is rendered
    await waitFor(() => {
      expect(screen.getByText('Test Task')).toBeInTheDocument();
    });
  });

  test('shows loading state', () => {
    // Update mock to return loading state
    require('../hooks/useTasks').useTasks.mockReturnValue({
      tasks: [],
      loading: true,
      error: null,
      createTask: jest.fn(),
      updateTask: jest.fn(),
      deleteTask: jest.fn(),
      toggleTaskCompletion: jest.fn()
    });

    render(
      <MemoryRouter>
        <TaskList userId={userId} />
      </MemoryRouter>
    );

    // Check if loading spinner is rendered
    expect(screen.getByRole('status')).toBeInTheDocument();
  });

  test('shows error message', () => {
    // Update mock to return error state
    require('../hooks/useTasks').useTasks.mockReturnValue({
      tasks: [],
      loading: false,
      error: 'Failed to fetch tasks',
      createTask: jest.fn(),
      updateTask: jest.fn(),
      deleteTask: jest.fn(),
      toggleTaskCompletion: jest.fn()
    });

    render(
      <MemoryRouter>
        <TaskList userId={userId} />
      </MemoryRouter>
    );

    // Check if error message is rendered
    expect(screen.getByText('Failed to fetch tasks')).toBeInTheDocument();
  });
});