// import React from "react";
import { useState, useEffect } from 'react'
// import { useParams } from 'react-router-dom';

  // You can now send this `id` to your FastAPI backend
  // e.g., fetch(`http://localhost:8000/users/${id}`)

  
const UserList = () => {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Replace this URL with your actual API endpoint
    fetch('http://localhost:8000/users')
      .then(response => response.json())
      .then(data => {
        setUsers(data);
        setLoading(false);
      })
      .catch(error => {
        console.error('Error fetching user data:', error);
        setLoading(false);
      });
  }, []);

  if (loading) return <p>Loading users...</p>;

  return (
    <div>
      <h2>User List</h2>
      <ul>
        {users}
        {/* {users.map(user => (
          <li key={user.id}>{user.name}</li> // Customize fields as needed
        ))} */}
      </ul>
    </div>
  );
};

export default UserList;