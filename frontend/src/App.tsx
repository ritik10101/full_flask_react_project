import React from "react";
import TasksPage from "./pages/TasksPage";

const App: React.FC = () => {
  return (
    <div className="app-shell">
      <div className="app-container">
        <TasksPage />
      </div>
    </div>
  );
};

export default App;
