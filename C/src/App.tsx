import { BrowserRouter as Router, Routes, Route } from "react-router";
import Login from "./pages/Login";
import Feed from "./pages/Feed";
import "./App.css";

const App = () => {
  return (
    <Router>
      <Routes>
        <Route path="/feed" element={<Feed />} />
        <Route path="/login" element={<Login />} />
        <Route path="*" element={<Login />} />
      </Routes>
    </Router>
  );
};

export default App;
