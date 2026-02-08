// frontend/src/components/TaskDetail/TaskDetail.jsx
import React from 'react';

const TaskDetail = ({ task, onEdit, onDelete, onBack }) => {
  if (!task) {
    return (
      <div className="flex justify-center items-center h-64">
        <p className="text-gray-500">Select a task to view details</p>
      </div>
    );
  }

  const handleEdit = () => {
    onEdit(task);
  };

  const handleDelete = () => {
    onDelete(task.id);
  };

  return (
    <div className="bg-white rounded-lg shadow-md overflow-hidden">
      <div className="p-6">
        <div className="flex justify-between items-start">
          <div>
            <h2 className={`text-2xl font-bold mb-2 ${
              task.completed ? 'line-through text-gray-500' : 'text-gray-900'
            }`}>
              {task.title}
            </h2>
            <div className="flex items-center mb-4">
              <span className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium ${
                task.completed 
                  ? 'bg-green-100 text-green-800' 
                  : 'bg-yellow-100 text-yellow-800'
              }`}>
                {task.completed ? 'Completed' : 'Pending'}
              </span>
              <span className="ml-3 text-sm text-gray-500">
                ID: {task.id.substring(0, 8)}
              </span>
            </div>
          </div>
          <button
            onClick={onBack}
            className="text-gray-500 hover:text-gray-700 focus:outline-none"
            aria-label="Back to task list"
          >
            <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 19l-7-7m0 0l7-7m-7 7h18" />
            </svg>
          </button>
        </div>

        {task.description && (
          <div className="mb-6">
            <h3 className="text-lg font-medium text-gray-900 mb-2">Description</h3>
            <p className="text-gray-700 whitespace-pre-wrap">{task.description}</p>
          </div>
        )}

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <div>
            <h3 className="text-lg font-medium text-gray-900 mb-2">Created</h3>
            <p className="text-gray-700">
              {new Date(task.created_at).toLocaleString()}
            </p>
          </div>
          <div>
            <h3 className="text-lg font-medium text-gray-900 mb-2">Last Updated</h3>
            <p className="text-gray-700">
              {new Date(task.updated_at).toLocaleString()}
            </p>
          </div>
        </div>

        <div className="flex space-x-4">
          <button
            onClick={handleEdit}
            className="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-4 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
          >
            Edit Task
          </button>
          <button
            onClick={handleDelete}
            className="flex-1 bg-red-600 hover:bg-red-700 text-white font-medium py-2 px-4 rounded-md focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2"
          >
            Delete Task
          </button>
        </div>
      </div>
    </div>
  );
};

export default TaskDetail;