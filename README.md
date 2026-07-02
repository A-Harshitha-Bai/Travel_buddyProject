# Travel Buddy

A Flask-based web application for travel planning and group trip coordination. Users can browse available travel plans, join trips, and administrators can manage travel plans and view join requests.

## Features

- **User Authentication**: Register and login functionality for users
- **Admin Panel**: Admin-only access to manage travel plans and view requests
- **Travel Plans**: Browse available travel plans with details like source, destination, duration, and travel mode
- **Join Requests**: Users can request to join travel plans
- **Request Management**: Admins can view and manage join requests
- **Responsive UI**: Clean and modern interface with custom styling

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML, CSS, Jinja2 Templates
- **Database Connector**: mysql-connector-python

## Prerequisites

- Python 3.8+
- MySQL Server
- pip (Python package manager)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd travel_buddy
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install flask mysql-connector-python
   ```

## Database Setup

1. **Create a MySQL database**
   ```sql
   CREATE DATABASE internship;
   ```

2. **Create the required tables**

   ```sql
   USE internship;

   CREATE TABLE users_buddy (
       id INT AUTO_INCREMENT PRIMARY KEY,
       name VARCHAR(100) NOT NULL,
       email VARCHAR(100) UNIQUE NOT NULL,
       password VARCHAR(100) NOT NULL
   );

   CREATE TABLE plans (
       id INT AUTO_INCREMENT PRIMARY KEY,
       name VARCHAR(100) NOT NULL,
       source VARCHAR(100) NOT NULL,
       destination VARCHAR(100) NOT NULL,
       days INT NOT NULL,
       date DATE NOT NULL,
       description TEXT,
       mode VARCHAR(50) NOT NULL
   );

   CREATE TABLE requests (
       id INT AUTO_INCREMENT PRIMARY KEY,
       traveler_name VARCHAR(100) NOT NULL,
       plan_destination VARCHAR(100) NOT NULL
   );
   ```

3. **Update database credentials**

   Edit `config.py` and `app.py` to match your MySQL credentials:
   ```python
   host="localhost",
   user="your_username",
   password="your_password",
   database="internship"
   ```

## Usage

1. **Run the application**
   ```bash
   python app.py
   ```

2. **Access the application**
   - Open your browser and navigate to: `http://localhost:5000`

## Admin Credentials

- **Email**: admin@travelbuddy.com
- **Password**: admin123

## Project Structure

```
travel_buddy/
├── app.py                 # Main Flask application
├── config.py              # Database configuration
├── static/                # Static assets (CSS, images)
│   ├── style.css
│   ├── bus_bg.png
│   ├── bus_card_thumbnail.png
│   └── bus_hero_banner.png
├── templates/              # HTML templates
│   ├── login.html
│   ├── register.html
│   ├── admin_login.html
│   ├── home.html
│   ├── add.html
│   ├── joined.html
│   ├── info.html
│   ├── requests.html
│   └── view_request.html
├── venv/                  # Virtual environment
└── README.md              # This file
```

## Routes

- `/` - User login page
- `/register` - User registration page
- `/admin` - Admin login page
- `/home` - Home page displaying travel plans
- `/add` - Add new travel plan (admin only)
- `/join/<id>` - Join a travel plan
- `/delete/<id>` - Delete a travel plan (admin only)
- `/requests` - View join requests (admin only)
- `/delete_request/<id>` - Delete a join request (admin only)
- `/view_request/<id>` - View specific join request details (admin only)
- `/logout` - Logout and clear session

## Development

The application runs in debug mode by default. For production deployment:

1. Set `debug=False` in `app.py`
2. Use a production WSGI server like Gunicorn or uWSGI
3. Use environment variables for sensitive credentials
4. Implement proper password hashing (e.g., bcrypt)
5. Add CSRF protection for forms

## License

This project is open source and available for educational purposes.
