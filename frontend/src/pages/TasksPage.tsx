import React, { useEffect, useState } from "react";
import { Task, TaskPayload } from "../types";
import { createTask, deleteTask, getTasks, updateTask } from "../api/tasks";
import TaskForm from "../components/TaskForm";
import TaskList from "../components/TaskList";

const TasksPage: React.FC = () => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [editingTask, setEditingTask] = useState<Task | null>(null);

  const loadTasks = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await getTasks();
      setTasks(data);
    } catch (err: any) {
      setError(err.message || "Failed to load tasks");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTasks();
  }, []);

  const handleCreate = async (payload: TaskPayload) => {
    setError(null);
    try {
      const created = await createTask(payload);
      setTasks((prev) => [...prev, created]);
    } catch (err: any) {
      setError(err.message || "Failed to create task");
    }
  };

  const handleUpdate = async (payload: TaskPayload) => {
    if (!editingTask) return;
    setError(null);
    try {
      const updated = await updateTask(editingTask.id, payload);
      setTasks((prev) =>
        prev.map((t) => (t.id === updated.id ? updated : t))
      );
      setEditingTask(null);
    } catch (err: any) {
      setError(err.message || "Failed to update task");
    }
  };

  const handleDelete = async (task: Task) => {
    const confirmDelete = window.confirm(
      `Delete task “${task.title}”? This cannot be undone.`
    );
    if (!confirmDelete) return;

    setError(null);
    try {
      await deleteTask(task.id);
      setTasks((prev) => prev.filter((t) => t.id !== task.id));
    } catch (err: any) {
      setError(err.message || "Failed to delete task");
    }
  };

  const isEditing = Boolean(editingTask);

  return (
    <>
      <header className="app-header">
        <div>
          <h1 className="app-title">Tasks & Comments</h1>
          <p className="app-subtitle">
            Minimal task board with solid API foundations.
          </p>
        </div>
        <span className="badge-pill">
          {tasks.length === 0 ? "No tasks yet" : `${tasks.length} task(s)`}
        </span>
      </header>

      {error && <div className="error-banner">{error}</div>}

      <section className="section">
        <div className="section-title-row">
          <h2 className="section-title">{isEditing ? "Edit Task" : "Add Task"}</h2>
        </div>

        <div className="card">
          <TaskForm
            initialTask={editingTask}
            onSubmit={isEditing ? handleUpdate : handleCreate}
            onCancel={() => setEditingTask(null)}
          />
        </div>
      </section>

      <section className="section">
        <div className="section-title-row">
          <h2 className="section-title">Task List</h2>
        </div>

        <div className="card">
          {loading ? (
            <div className="empty-state">Loading tasks…</div>
          ) : (
            <TaskList
              tasks={tasks}
              onEdit={setEditingTask}
              onDelete={handleDelete}
            />
          )}
        </div>
      </section>
    </>
  );
};

export default TasksPage;
