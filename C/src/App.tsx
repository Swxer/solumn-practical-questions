import { BrowserRouter as Router, Routes, Route } from "react-router";
import Login from "./pages/Login";
import Welcome from "./pages/Welcome";
import "./App.css";

const App = () => {
  return (
    <Router>
      <Routes>
        <Route path="/feed" element={<Welcome />} />
        <Route path="/login" element={<Login />} />
        <Route path="*" element={<Login />} />
      </Routes>
    </Router>
  );
};

export default App;
