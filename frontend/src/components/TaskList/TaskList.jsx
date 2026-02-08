// frontend/src/components/TaskList/TaskList.jsx
import React, { useState, useEffect } from 'react';
import { useTasks } from '../../hooks/useTasks';
import { useNotification } from '../../hooks/useNotification';
import TaskItem from '../TaskItem/TaskItem';
import TaskForm from '../TaskForm/TaskForm';

const TaskList = ({ userId }) => {
  const {
    tasks,
    loading,
    error,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion
  } = useTasks(userId);

  const { showNotification } = useNotification();
  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState(null);

  const handleCreateTask = async (taskData) => {
    try {
      await createTask(taskData);
      setShowForm(false);
      showNotification('Task created successfully!', 'success');
    } catch (err) {
      console.error('Failed to create task:', err);
      showNotification('Failed to create task.', 'error');
    }
  };

  const handleUpdateTask = async (taskId, taskData) => {
    try {
      await updateTask(taskId, taskData);
      setEditingTask(null);
      showNotification('Task updated successfully!', 'success');
    } catch (err) {
      console.error('Failed to update task:', err);
      showNotification('Failed to update task.', 'error');
    }
  };

  const handleDeleteTask = async (taskId) => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      try {
        await deleteTask(taskId);
        showNotification('Task deleted successfully!', 'success');
      } catch (err) {
        console.error('Failed to delete task:', err);
        showNotification('Failed to delete task.', 'error');
      }
    }
  };

  const handleEditClick = (task) => {
    setEditingTask(task);
    setShowForm(true);
  };

  const handleToggleCompletion = async (task) => {
    try {
      await toggleTaskCompletion(task.id, !task.completed);
      const message = task.completed
        ? 'Task marked as pending!'
        : 'Task marked as completed!';
      showNotification(message, 'success');
    } catch (err) {
      console.error('Failed to toggle task completion:', err);
      showNotification('Failed to update task status.', 'error');
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (error) {
    showNotification(error, 'error');
    return (
      <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
        <strong className="font-bold">Error! </strong>
        <span className="block sm:inline">{error}</span>
      </div>
    );
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-2xl font-bold text-gray-800">Your Tasks</h2>
        <button
          onClick={() => {
            setEditingTask(null);
            setShowForm(!showForm);
          }}
          className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline"
        >
          {showForm ? 'Cancel' : 'Add New Task'}
        </button>
      </div>

      {showForm && (
        <div className="mb-6 bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold mb-4">
            {editingTask ? 'Edit Task' : 'Create New Task'}
          </h3>
          <TaskForm
            task={editingTask}
            onSubmit={editingTask ? handleUpdateTask : handleCreateTask}
            onCancel={() => {
              setShowForm(false);
              setEditingTask(null);
            }}
          />
        </div>
      )}

      {tasks.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-gray-500 text-lg">No tasks yet. Create your first task!</p>
        </div>
      ) : (
        <div className="space-y-4">
          {tasks.map((task) => (
            <TaskItem
              key={task.id}
              task={task}
              onEdit={handleEditClick}
              onDelete={handleDeleteTask}
              onToggleCompletion={handleToggleCompletion}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default TaskList;