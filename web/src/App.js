import React from 'react';
import ContentList from './components/ContentList';
import './App.css';

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>AI Robotics Textbook</h1>
        <p>Interactive Learning Platform for Robotics and AI</p>
      </header>
      <main>
        <ContentList />
      </main>
    </div>
  );
}

export default App;