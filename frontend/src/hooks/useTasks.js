// frontend/src/hooks/useTasks.js
import { useState, useEffect } from 'react';
import apiClient from '../services/apiClient';

export const useTasks = (userId) => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch tasks for the user
  const fetchTasks = async () => {
    if (!userId) {
      setError('User ID is required');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.get(`/users/${userId}/tasks`);
      setTasks(response.data);
    } catch (err) {
      setError(err.response?.data?.message || err.message || 'Failed to fetch tasks');
      console.error('Error fetching tasks:', err);
    } finally {
      setLoading(false);
    }
  };

  // Create a new task
  const createTask = async (taskData) => {
    if (!userId) {
      throw new Error('User ID is required');
    }

    try {
      const response = await apiClient.post(`/users/${userId}/tasks`, taskData);
      const newTask = response.data;
      
      // Optimistically update the UI
      setTasks(prev => [...prev, newTask]);
      
      return newTask;
    } catch (err) {
      const errorMessage = err.response?.data?.message || err.message || 'Failed to create task';
      setError(errorMessage);
      console.error('Error creating task:', err);
      throw err;
    }
  };

  // Update an existing task
  const updateTask = async (taskId, taskData) => {
    if (!userId) {
      throw new Error('User ID is required');
    }

    try {
      const response = await apiClient.put(`/users/${userId}/tasks/${taskId}`, taskData);
      const updatedTask = response.data;
      
      // Optimistically update the UI
      setTasks(prev => prev.map(task => task.id === taskId ? updatedTask : task));
      
      return updatedTask;
    } catch (err) {
      const errorMessage = err.response?.data?.message || err.message || 'Failed to update task';
      setError(errorMessage);
      console.error('Error updating task:', err);
      throw err;
    }
  };

  // Delete a task
  const deleteTask = async (taskId) => {
    if (!userId) {
      throw new Error('User ID is required');
    }

    try {
      await apiClient.delete(`/users/${userId}/tasks/${taskId}`);
      
      // Optimistically update the UI
      setTasks(prev => prev.filter(task => task.id !== taskId));
    } catch (err) {
      const errorMessage = err.response?.data?.message || err.message || 'Failed to delete task';
      setError(errorMessage);
      console.error('Error deleting task:', err);
      throw err;
    }
  };

  // Toggle task completion status
  const toggleTaskCompletion = async (taskId, completed) => {
    if (!userId) {
      throw new Error('User ID is required');
    }

    try {
      const response = await apiClient.patch(`/users/${userId}/tasks/${taskId}/complete`, null, {
        params: { completed }
      });
      const updatedTask = response.data;
      
      // Optimistically update the UI
      setTasks(prev => prev.map(task => 
        task.id === taskId ? { ...task, completed: updatedTask.completed } : task
      ));
      
      return updatedTask;
    } catch (err) {
      const errorMessage = err.response?.data?.message || err.message || 'Failed to toggle task completion';
      setError(errorMessage);
      console.error('Error toggling task completion:', err);
      throw err;
    }
  };

  // Fetch tasks when userId changes
  useEffect(() => {
    fetchTasks();
  }, [userId]);

  return {
    tasks,
    loading,
    error,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion
  };
};