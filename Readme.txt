# 🍋 Little Lemon Restaurant - Capstone Project

This is the final project for the **Meta Back-End Developer Professional Certificate**. It's a full-stack Django application for a restaurant, featuring a table booking system, a menu API, and user authentication.

---

## 🚀 Features
*   **Table Booking**: Interactive booking system with data validation.
*   **Menu API**: Full CRUD capabilities for restaurant menu items.
*   **Authentication**: Secure user registration and login using **Djoser** and **Token-based Auth**.
*   **Testing**: Unit tests for models to ensure data integrity.

---

## 🛠️ Tech Stack
*   **Framework**: Django 4.2+
*   **API**: Django REST Framework (DRF)
*   **Auth**: Djoser & REST Framework Authtoken
*   **Database**: SQLite / MySQL
*   **Tools**: Insomnia, Git, Python

---

## 🧪 How to Test (API Endpoints)

Use the following endpoints to review the application. You can use **Insomnia** or the **Django Browsable API**.

### 1. Static Web Content
*   **Home Page**: `http://127.0.0.1:8000/`
*   **Booking Page**: `http://127.0.0.1:8000/book/`

### 2. Authentication (Djoser)
*   **Register User**: `POST http://127.0.0.1:8000/auth/users/`
*   **Get Auth Token**: `POST http://127.0.0.1:8000/auth/token/login/`

### 3. API Endpoints
*   **Menu Items**: `GET http://127.0.0.1:8000/api/menu-items/`
*   **Bookings**: `GET http://127.0.0.1:8000/api/booking/` (Requires Token)

---

## ⚙️ Installation & Setup
1. Clone the repository.
2. Install dependencies:  
   `pip install -r requirements.txt`
3. Run migrations:  
   `python manage.py migrate`
4. Start the server:  
   `python manage.py runserver`
5. Run tests:  
   `python manage.py test`
   
### 🔑 How to access the Admin Panel / Protected API
Since the local database is provided, you can use the existing superuser or create your own:

1. **To create a new superuser**:
   run `python manage.py createsuperuser` and follow the prompts.

2. **To change the existing admin password**:
   run `python manage.py changepassword admin`

3. **To login**:
   Go to `http://127.0.0.1:8000/admin/` or use the credentials for the `/auth/token/login/` endpoint.
---
*Developed by Wiktor Zaremba as part of the Meta Back-End Certification.*