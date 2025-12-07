export interface Task {
  id: number;
  title: string;
  description: string | null;
  created_at: string;
  updated_at: string;
}

export interface TaskPayload {
  title: string;
  description?: string | null;
}
