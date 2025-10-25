# 🎓 Student Management System (Django REST Framework + JWT)

A backend system built with **Django REST Framework (DRF)** that manages **students, departments, and learning skills** with **JWT authentication** using SimpleJWT.  
This project provides secure APIs for managing users (admin, teacher, student) and student records.

---

## 🚀 Features

- User registration with roles (Admin, Student, Teacher)
- JWT authentication (login/logout)
- Student creation with department and learning skill assignment
- CRUD operations on Students, Departments, and Learning Skills
- Role-based permissions (extendable)
- Fully tested via Postman or frontend integration

---

## 🧩 Tech Stack

- **Backend:** Django 4.x, Django REST Framework
- **Authentication:** SimpleJWT (JSON Web Tokens)
- **Database:** SQLite (default)
- **Language:** Python 3.10
- **Environment:** Virtualenv

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/enigmatix/student_management_drf.git
cd student_management_drf
```

### 2. Create & Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # for Linux/Mac
venv\Scripts\activate   # for Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```

Server will run at:  
👉 http://127.0.0.1:8000/

---

## 🔐 JWT Authentication Setup

Make sure your `settings.py` includes:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}
```

### Token Endpoints

| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/api/token/` | POST | Get access & refresh token |
| `/api/token/refresh/` | POST | Refresh access token |

---

## 📘 API Endpoints

### **Accounts**
| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/register/` | POST | Register new user |
| `/api/token/` | POST | Login (JWT) |
| `/api/token/refresh/` | POST | Refresh token |

### **Students**
| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/students/` | GET | List all students |
| `/students/` | POST | Create student |
| `/students/{id}/` | GET | Retrieve student |
| `/students/{id}/` | PUT | Update student |
| `/students/{id}/` | DELETE | Delete student |

### **Departments**
| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/departments/` | GET | List departments |
| `/departments/` | POST | Create department |

### **Learning Skills**
| Endpoint | Method | Description |
|-----------|---------|-------------|
| `/learnings/` | GET | List learning skills |
| `/learnings/` | POST | Create learning skill |

---

## 🧪 Example Request (Register)

**POST /register/**
```json
{
  "firstname": "Zain",
  "lastname": "Choudry",
  "email": "zain@example.com",
  "phone": "1234567890",
  "role": "student",
  "password": "Password123",
  "confirm_password": "Password123"
}
```

**Response:**
```json
{
  "firstname": "Zain",
  "lastname": "Choudry",
  "email": "zain@example.com",
  "role": "student"
}
```

---

## 🧰 Contribution

1. Fork the repo  
2. Create a new branch (`feature-name`)  
3. Commit changes  
4. Push and create a PR  

---

## 🧑‍💻 Author

**Zain Choudry (enigmatix)**  
📧 Email: razzaqzain546@gmail.com  
💼 GitHub: [enigmatix]https://github.com/zainchodry

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.