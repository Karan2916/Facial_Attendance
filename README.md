#Facial Attendance

# Facial_Attendance

A simple Python web-application for attendance management via facial recognition. This project allows adding students, marking attendance by detecting faces, and retrieving attendance records through a web dashboard.

---

## 🚀 Files

- **app.py** — Main server / web app entry point.  
- **add_student.py** — Script to register new students (collect face data).  
- **attendance_check.py** — Runs face detection to mark attendance.  
- **retrieve_attendance.py** — For querying attendance history.  
- **t3.py** — (Miscellaneous script — explain what this does).  
- **index.html** and **dashboard.html** — HTML pages in the repository root.

## Configure MongoDB

All MongoDB-backed scripts read the connection string from the
`MONGODB_URI` environment variable. Set it in your shell or operating-system
environment before starting an app. The application exits with a clear error
if it is missing. Do not put database credentials in source files or commit
them to the repository.

---

## 🔍 Features

- Add new students (capture images for each student)  
- Detect faces and mark attendance automatically  
- Dashboard for viewing attendance records  
- Retrieve attendance by student or by date  

---


