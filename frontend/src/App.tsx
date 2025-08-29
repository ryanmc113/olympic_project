// import { useState, useEffect } from 'react'
import './App.css'
import Athletes from "./components/Athletes";
import { BrowserRouter as Router, Route, Routes } from "react-router-dom";
import Home from './components/Home';

function App() {
  return (
      <Router>
      <Routes>
        <Route path="/users" element={<Athletes />} />
        <Home/>
      </Routes>
    </Router>
  )
}

export default App
