# Smart Attendance System

An AI-powered attendance management system that automates student attendance using facial recognition and ID card scanning. The system is designed to reduce manual attendance work, improve accuracy, and provide a centralized platform for managing student attendance.

## Project Overview

The Smart Attendance System combines computer vision, facial recognition, ID card scanning, and a modern web application to automate the attendance process.

The system can:

- Register students and their details
- Capture and register student faces
- Recognize registered students using facial recognition
- Scan student ID cards
- Record attendance automatically
- Prevent duplicate attendance entries
- Store student and attendance records
- Provide a web-based interface for managing the system

## Key Features

### Face Recognition

- Captures student face images through a camera
- Registers faces for individual students
- Recognizes registered students during attendance
- Uses computer vision for automated identification

### ID Card Scanning

- Scans student ID cards
- Extracts student identification information
- Helps verify student identity

### Attendance Management

- Automatically records attendance
- Stores date and attendance time
- Maintains student attendance history
- Reduces manual attendance work

### Student Management

- Student registration
- Student ID management
- Class and section information
- Student record management

### Web Application

- Modern frontend interface
- Backend API for application logic
- Real-time communication between frontend and backend
- REST API architecture

## Technology Stack

### Frontend

- React.js
- JavaScript
- HTML
- CSS
- Axios
- Vite

### Backend

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

### AI & Computer Vision

- OpenCV
- Face Recognition
- Computer Vision
- Facial Feature Processing

### Development Tools

- Git
- GitHub
- VS Code
- Python Virtual Environment

## Project Architecture

```text
SmartAttendanceAI/
│
├── ai/
│   └── AI-related modules
│
├── backend/
│   ├── API routes
│   ├── database models
│   ├── schemas
│   └── backend services
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── scanner/
│   ├── camera.py
│   ├── face_detector.py
│   ├── face_recognition.py
│   ├── id_scanner.py
│   └── scanner.py
│
├── tests/
│
├── check_students.py
├── requirements.txt
├── .gitignore
└── README.md
