import React, { useEffect, useState } from "react";
import { Task, TaskPayload } from "../types";

interface TaskFormProps {
  onSubmit: (payload: TaskPayload) => void;
  initialTask?: Task | null;
  onCancel?: () => void;
}

const TaskForm: React.FC<TaskFormProps> = ({
  onSubmit,
  initialTask,
  onCancel,
}) => {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState<string>("");

  useEffect(() => {
    if (initialTask) {
      setTitle(initialTask.title);
      setDescription(initialTask.description || "");
    } else {
      setTitle("");
      setDescription("");
    }
  }, [initialTask]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!title.trim()) return;

    onSubmit({
      title: title.trim(),
      description: description.trim() || undefined,
    });

    if (!initialTask) {
      setTitle("");
      setDescription("");
    }
  };

  const isEditing = Boolean(initialTask);

  return (
    <form onSubmit={handleSubmit} className="form-grid">
      <div className="form-row">
        <label className="label" htmlFor="task-title">
          Title
        </label>
        <input
          id="task-title"
          className="input"
          type="text"
          placeholder="e.g. Plan sprint retro"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
      </div>

      <div className="form-row">
        <label className="label" htmlFor="task-description">
          Description
        </label>
        <textarea
          id="task-description"
          className="textarea"
          placeholder="Optional details, links, or notes…"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
      </div>

      <div className="btn-row">
        <button type="submit" className="btn btn-primary">
          {isEditing ? "Update Task" : "Add Task"}
        </button>
        {isEditing && onCancel && (
          <button
            type="button"
            className="btn btn-secondary"
            onClick={onCancel}
          >
            Cancel
          </button>
        )}
      </div>
    </form>
  );
};

export default TaskForm;
