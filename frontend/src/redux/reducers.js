// frontend/src/redux/reducers.js
// Folder: frontend/src/redux
// File: reducers.js

import { combineReducers } from 'redux';
import userReducer from './slices/userSlice';

const rootReducer = combineReducers({
  user: userReducer,
});

export default rootReducer;
