import React, { useState } from 'react';
import axiosInstance from '../../axiosConfig';
import { useNavigate } from 'react-router-dom';
import Editor from '../common/Editor';

const CreateBlog = () => {
    const [createdDate, setCreatedDate] = useState('');
    const navigate = useNavigate();

    const handleSave = async (title, content) => {
        try {
            console.log('Sending data:', { title, content, created_at: createdDate || new Date().toISOString() });
            const response = await axiosInstance.post('blogs/', {
                title,
                content,
                created_at: createdDate || new Date().toISOString()
            });
            if (response.status === 201) {
                navigate('/blogs');
            }
        } catch (error) {
            console.error('Error creating blog:', error.response?.data || error.message);
        }
    };

    return (
        <div className="create-blog-container">
            <h1>Create Blog</h1>
            <input
                type="datetime-local"
                value={createdDate}
                onChange={(e) => setCreatedDate(e.target.value)}
            />
            <Editor
                initialTitle=""
                initialContent=""
                onSave={handleSave}
            />
        </div>
    );
};

export default CreateBlog;
