🔐 Login & Signup System (Django)

This is a simple Login and Signup system made using Django.
It allows users to create an account, log in, and access a dashboard page.

🚀 Features
👤 User Signup (Create account)
🔑 User Login (Authentication)
🔒 Password protection (Django secure system)
🏠 Redirect to home/dashboard after login
❌ Error message for wrong login or duplicate username
🎨 Simple black & white UI design
🛠️ Tech Used
Python
Django
HTML
CSS
SQLite (default database)
📂 Pages
/signup → Create new account
/login → Login page
/ → Home/Dashboard page
⚙️ How it works
Signup:
User enters username, email, password
System checks if username already exists
If not, account is created
Login:
User enters username and password
System verifies using Django authentication
If correct → user is logged in
If wrong → error message shown
▶️ Run Project
1. Install Django
pip install django
2. Run migrations
python manage.py makemigrations
python manage.py migrate
3. Start server
python manage.py runserver
💡 Key Learning

This project helps to understand:

How login system works in Django
How signup creates new users
How authentication is handled
Basic form handling (POST method)
CSRF protection in forms
📌 Future Improvements
Add logout feature
Add password reset
Add user profile page
Connect with real dashboard data
👨‍💻 Author

Made for learning Django authentication system.
