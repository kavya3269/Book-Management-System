# 📚 Book Management System

A web-based digital library application developed using Django. It provides different levels of access for guests, registered users and administrators.

## ✨ Features

### Guest Users
- Browse up to 10 books.
- Access login and registration options.

### Registered Users
- Explore the complete book collection.
- Search and filter books.
- Open and read available book PDFs.

### Administrator
- Add new books.
- Edit existing books.
- Delete books.
- Upload book covers and PDF files.
- Manage the book collection.

## 🛠️ Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite

## ⚙️ Installation and Setup

1. Clone this repository.
2. Create a virtual environment:

   `python -m venv venv`

3. Activate the virtual environment:

   `venv\Scripts\activate`

4. Install dependencies:

   `pip install -r requirements.txt`

5. Apply migrations:

   `python manage.py migrate`

6. Create an administrator account:

   `python manage.py createsuperuser`

7. Start the development server:

   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/` in your browser.

## 📌 Important Note

Uploaded book PDFs and media files are not included in this repository. The application requires appropriate media files to display book covers and PDFs.

## 👩‍💻 Developer

Developed as a Django web development project.