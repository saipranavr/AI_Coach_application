// src/App.tsx
import React from "react";
import CameraFeed from "./components/CameraFeed";
import { WebSocketProvider } from "./components/WebSocketProvider";

const App: React.FC = () => {
  return (

    <WebSocketProvider url="ws://localhost:9084">
    
      <div className="container mx-auto p-4">
        <CameraFeed />
      </div>
    </WebSocketProvider>
  );
};

export default App;