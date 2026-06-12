# Crime Reporting System

## Overview

Crime Reporting System is a web-based application developed using Python, Flask, HTML, CSS, and SQLite. The system allows users to report crimes online by submitting complaint details through a simple web interface. All complaints are stored securely in a database and can be viewed through the complaint management page.

This project is designed for B.Tech Computer Science students to demonstrate web development, database management, and backend programming skills.

---

## Features

* Register new crime complaints
* Store complaint information in SQLite database
* View all submitted complaints
* User-friendly interface
* Responsive design
* Lightweight and easy to deploy

---

## Technologies Used

### Frontend

* HTML5
* CSS3

### Backend

* Python
* Flask

### Database

* SQLite

---

## Project Structure

```text
crime_reporting_system/

│
├── app.py
├── crime.db
│
├── templates/
│   ├── index.html
│   └── complaints.html
│
├── static/
│   └── style.css
│
└── requirements.txt
```

---

## System Requirements

* Python 3.10 or higher
* Flask
* Web Browser

---

## Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/crime-reporting-system.git
```

### Step 2: Move into Project Directory

```bash
cd crime-reporting-system
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Application

```bash
python app.py
```

### Step 5: Open Browser

```text
http://127.0.0.1:5000
```

---

## Database Schema

### complaints Table

| Field       | Type    |
| ----------- | ------- |
| id          | Integer |
| name        | Text    |
| email       | Text    |
| crime_type  | Text    |
| location    | Text    |
| description | Text    |

---

## Working

1. User opens the homepage.
2. User fills out the complaint form.
3. Complaint data is saved in SQLite database.
4. User is redirected to the complaints page.
5. Administrator can view all submitted complaints.

---

## Future Enhancements

* User Authentication
* Admin Dashboard
* Complaint Status Tracking
* File Upload for Evidence
* Email Notifications
* Search and Filter Options
* Crime Analytics Dashboard
* Police Officer Login
* Complaint PDF Reports

---

## Learning Outcomes

This project demonstrates:

* Flask Framework
* Python Programming
* Database Operations
* CRUD Functionality
* HTML and CSS Design
* Web Application Development

---

## Author

**Praveen Chaubey**

B.Tech CSE

SHEAT Group of Institutions

Expected Graduation: 2028

---

## License

This project is developed for educational and academic purposes.
