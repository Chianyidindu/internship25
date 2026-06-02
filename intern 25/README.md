# Task Manager - Flask Web Application

A beautiful and functional task management web application built with Flask. This project demonstrates core Flask concepts including user authentication, database operations, CRUD functionality, and modern web design.

## Features

### 🔐 User Authentication
- User registration and login system
- Secure password hashing
- Session management
- User-specific task isolation

### 📝 Task Management
- Create, read, update, and delete tasks
- Mark tasks as complete/incomplete
- Add task descriptions and due dates
- Task status tracking

### 🎨 Modern UI/UX
- Responsive design (works on desktop, tablet, mobile)
- Beautiful gradient background
- Bootstrap 5 styling
- Font Awesome icons
- Smooth animations and hover effects

### 📊 Dashboard Features
- Task summary statistics
- Visual task cards with status indicators
- Quick action buttons for each task
- Empty state with helpful guidance

## Technical Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome
- **Authentication**: Werkzeug password hashing

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone/Download the Project
Make sure you have all the project files in your directory.

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

### Step 4: Access the Application
Open your web browser and go to: `http://localhost:5000`

## How to Use

1. **Register**: Create a new account with username, email, and password
2. **Login**: Sign in with your credentials
3. **Add Tasks**: Click "Add New Task" to create tasks with titles, descriptions, and due dates
4. **Manage Tasks**: 
   - Toggle completion status with the checkmark button
   - Edit task details with the edit button
   - Delete tasks with the trash button
5. **View Statistics**: See your task summary on the dashboard

## Project Structure

```
task-manager/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Landing page
│   ├── register.html     # User registration
│   ├── login.html        # User login
│   ├── dashboard.html    # Main dashboard
│   ├── add_task.html     # Add new task form
│   └── edit_task.html    # Edit task form
└── tasks.db              # SQLite database (created automatically)
```

## Flask Concepts Demonstrated

### 1. **Routing & Views**
- URL routing with `@app.route()`
- HTTP methods (GET, POST)
- URL parameters and dynamic routes

### 2. **Database Models**
- SQLAlchemy ORM
- User and Task models with relationships
- Database migrations and schema

### 3. **User Authentication**
- Password hashing with Werkzeug
- Session management
- Login/logout functionality

### 4. **Form Handling**
- HTML forms with Flask-WTF
- Form validation and processing
- Flash messages for user feedback

### 5. **Template Inheritance**
- Jinja2 templating engine
- Base template with blocks
- Template inheritance and includes

### 6. **CRUD Operations**
- Create: Add new tasks
- Read: Display tasks on dashboard
- Update: Edit task details and toggle completion
- Delete: Remove tasks

### 7. **Security Features**
- Password hashing
- User session management
- Input validation
- SQL injection prevention (via SQLAlchemy)

## Customization Ideas

You can extend this project by adding:
- Task categories/tags
- Task priority levels
- Email notifications for due dates
- Task sharing between users
- File attachments
- Task search and filtering
- Dark/light theme toggle
- Mobile app version

## Learning Outcomes

This project covers essential Flask concepts:
- ✅ Flask application structure
- ✅ Database integration with SQLAlchemy
- ✅ User authentication and sessions
- ✅ Form handling and validation
- ✅ Template rendering with Jinja2
- ✅ RESTful routing
- ✅ Security best practices
- ✅ Responsive web design

## Presentation Tips

When presenting to your instructor, highlight:

1. **Clean Code Structure**: Well-organized, readable code
2. **Security**: Password hashing and session management
3. **User Experience**: Intuitive interface and responsive design
4. **Database Design**: Proper relationships and data integrity
5. **Flask Best Practices**: Following Flask conventions and patterns

## Troubleshooting

- **Database Issues**: Delete `tasks.db` and restart the app to reset the database
- **Port Already in Use**: Change the port in `app.py` or kill the existing process
- **Import Errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`

---
