# TanPay – Corporate Allowance System

TanPay is a backend system built with Django REST Framework for managing corporate allowances.  
Companies can allocate credit to their employees, and employees can purchase products from contracted shops using that credit.

---

## 🚀 Features

- JWT Authentication
- Custom User Model
- Multi-company support
- Wallet system for employees
- Shop & product management
- Company–Shop contracts
- Order & transaction tracking
- Admin panel powered by **django-unfold**
- Static files served via **WhiteNoise**
- Request logging with **django-sonar**
- Dockerized environment

---

## 📁 Project Structure

```

config/        -> Main project settings
apps/
├── accounts  -> Custom User and authentication
├── companies -> Company and Employee models
├── shops     -> Shops, Products, Contracts
├── wallet    -> Wallet and Transactions
├── orders    -> Orders and OrderItems
├── reports   -> Reporting module
└── core      -> Shared utilities and management commands

````

---

## 🛠 Tech Stack

- Python 3.12  
- Django  
- Django REST Framework  
- PostgreSQL  
- Docker & Docker Compose  
- JWT (SimpleJWT)  
- django-unfold  
- WhiteNoise  
- django-sonar  

---

## 🔧 Setup & Run

### 1. Clone project

```bash
git clone <repository-url>
cd tanpay
````

---

### 2. Create `.env` file

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=1
POSTGRES_DB=tanpay
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=db
POSTGRES_PORT=5432
ALLOWED_HOSTS=*
```

---

### 3. Build and run with Docker

```bash
docker-compose up --build
```

---

### 4. Apply migrations

```bash
docker-compose exec backend python manage.py makemigrations
docker-compose exec backend python manage.py migrate
```

---

### 5. Collect static files

```bash
docker-compose exec backend python manage.py collectstatic --noinput
```

---

### 6. Create admin (superuser)

```bash
docker-compose exec backend python manage.py createsuperuser
```

---

### 7. Seed fake data (optional)

Generate sample data for testing:

```bash
docker-compose exec backend python manage.py seed
```

Custom amounts:

```bash
docker-compose exec backend python manage.py seed --users=20 --companies=5
```

Reset database and reseed:

```bash
docker-compose exec backend python manage.py seed --reset
```

---

## 🌐 Access Points

* API Base URL: `http://localhost:8000/`
* Admin Panel: `http://localhost:8000/admin/`
* Swagger Docs (if enabled): `/swagger/`

---

## 🧩 Important Notes

* Authentication uses JWT (Bearer token)
* Custom user model is enabled
* Static files are served using WhiteNoise
* All services run inside Docker containers
* PostgreSQL is used as main database

---

## 📝 Development Tips

Restart containers after changes:

```bash
docker-compose restart
```

Rebuild after dependency changes:

```bash
docker-compose up --build
```

Access Django shell:

```bash
docker-compose exec backend python manage.py shell
```

---

## 📄 License

This project is developed as an academic / sample project and can be freely modified.
