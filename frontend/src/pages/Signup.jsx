import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Signup() {
  const navigate = useNavigate();

  return (
    <div className="container">
      <h2>Signup</h2>

      <input placeholder="Name" />
      <input placeholder="Email" />
      <input type="password" placeholder="Password" />

      <button onClick={() => navigate("/")}>
        Create Account
      </button>
    </div>
  );
}