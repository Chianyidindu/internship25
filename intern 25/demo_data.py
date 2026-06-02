#!/usr/bin/env python3
"""
Demo Data Script for Task Manager
Run this script to add sample users and tasks for demonstration
"""

from app import app, db, User, Task
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

def create_demo_data():
    with app.app_context():
        # Create demo user
        demo_user = User(
            username='demo_user',
            email='demo@example.com',
            password_hash=generate_password_hash('password123')
        )
        
        # Check if user already exists
        existing_user = User.query.filter_by(username='demo_user').first()
        if existing_user:
            print("Demo user already exists!")
            return
        
        db.session.add(demo_user)
        db.session.commit()
        
        # Create sample tasks
        tasks = [
            {
                'title': 'Complete Flask Project',
                'description': 'Finish the task manager application and prepare for presentation',
                'due_date': datetime.now() + timedelta(days=7),
                'completed': False
            },
            {
                'title': 'Study Database Design',
                'description': 'Review SQLAlchemy relationships and database normalization',
                'due_date': datetime.now() + timedelta(days=3),
                'completed': True
            },
            {
                'title': 'Learn Bootstrap Framework',
                'description': 'Practice responsive design and modern UI components',
                'due_date': datetime.now() + timedelta(days=5),
                'completed': False
            },
            {
                'title': 'Prepare Presentation',
                'description': 'Create slides and practice demo for instructor',
                'due_date': datetime.now() + timedelta(days=1),
                'completed': False
            },
            {
                'title': 'Review Flask Documentation',
                'description': 'Read through Flask best practices and security guidelines',
                'due_date': None,
                'completed': True
            }
        ]
        
        for task_data in tasks:
            task = Task(
                title=task_data['title'],
                description=task_data['description'],
                due_date=task_data['due_date'],
                completed=task_data['completed'],
                user_id=demo_user.id
            )
            db.session.add(task)
        
        db.session.commit()
        print("✅ Data created successfully!")
        print("📧 Username: demo_user")
        print("🔑 Password: password123")
        print("🌐 Login at: http://localhost:5000/login")

if __name__ == '__main__':
    create_demo_data()
