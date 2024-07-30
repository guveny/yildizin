// File: frontend/src/components/blogs/ListBlogs.js

import React, { useEffect, useState } from 'react';
import axiosInstance from '../../axiosConfig';
import { Link } from 'react-router-dom';
import './ListBlogs.css';

const ListBlogs = () => {
    const [blogs, setBlogs] = useState([]);

    useEffect(() => {
        fetchBlogs();
    }, []);

    const fetchBlogs = async () => {
        try {
            const response = await axiosInstance.get('blogs/');
            setBlogs(response.data);
        } catch (error) {
            console.error("There was an error fetching the blogs!", error);
        }
    };

    const handleToggleStatus = async (id) => {
        const blog = blogs.find(blog => blog.id === id);
        try {
            const response = await axiosInstance.patch(`blogs/${id}/`, { is_published: !blog.is_published });
            setBlogs(blogs.map(b => b.id === id ? { ...b, is_published: response.data.is_published } : b));
        } catch (error) {
            console.error("There was an error updating the blog status!", error);
        }
    };

    const handleDeleteBlog = async (id) => {
        try {
            await axiosInstance.delete(`blogs/${id}/`);
            setBlogs(blogs.filter(blog => blog.id !== id));
        } catch (error) {
            console.error("There was an error deleting the blog!", error);
        }
    };

    return (
        <div>
            <h1>Blogs</h1>
            <Link to="/create-blog" className="btn btn-primary">Create New Blog (+)</Link>
            <table>
                <thead>
                    <tr>
                        <th>Titles</th>
                        <th>Status</th>
                        <th>Created Date</th>
                        <th>Last Modified Date</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
                    {blogs.map(blog => (
                        <tr key={blog.id}>
                            <td>{blog.title}</td>
                            <td>
                                <label className="switch">
                                    <input 
                                        type="checkbox" 
                                        checked={blog.is_published} 
                                        onChange={() => handleToggleStatus(blog.id)} 
                                    />
                                    <span className="slider round"></span>
                                </label>
                            </td>
                            <td>{new Date(blog.created_at).toLocaleDateString()}</td>
                            <td>{new Date(blog.updated_at).toLocaleDateString()}</td>
                            <td>
                                <Link to={`/edit-blog/${blog.id}`} className="btn btn-secondary">Edit</Link>
                                <button onClick={() => handleDeleteBlog(blog.id)} className="btn btn-danger">Delete</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default ListBlogs;
