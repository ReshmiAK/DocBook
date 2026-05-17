# DocBook — Doctor Appointment Booking System
Django + PostgreSQL | Full-stack web app

---

## Features
- Patient registration & login
- Doctor profiles with specializations
- View available time slots per doctor
- Book appointments (duplicate slot prevention)
- Patient dashboard to view & cancel appointments
- Admin panel to manage everything (doctors, slots, bookings)

---

## Project Structure
```
docbook/
├── manage.py
├── requirements.txt
├── docbook/               # Project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── appointments/          # Main app
│   ├── models.py          # Doctor, Patient, TimeSlot, Appointment
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── templates/
│       └── appointments/
│           ├── home.html
│           ├── login.html
│           ├── register.html
│           ├── dashboard.html
│           ├── doctor_list.html
│           ├── doctor_detail.html
│           └── book_appointment.html
├── templates/
│   └── base.html
└── static/
```

---

## Setup Instructions

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create PostgreSQL database
```sql
CREATE DATABASE docbook_db;
CREATE USER postgres WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE docbook_db TO postgres;
```

### 3. Update settings.py
Edit `docbook/settings.py` and set your DB credentials:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'docbook_db',
        'USER': 'your_db_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create admin user
```bash
python manage.py createsuperuser
```

### 6. Run the server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

---

## Admin Panel
Visit: http://127.0.0.1:8000/admin/

From here you can:
- Add specializations (e.g. Cardiology, Dermatology)
- Create doctor users and their profiles
- Add time slots for each doctor
- View and update appointment statuses

### Quick setup via admin:
1. Go to admin → Add Specialization → e.g. "General Medicine"
2. Go to admin → Users → Add user for doctor (set name)
3. Go to admin → Doctors → Add Doctor, link to user, set specialization
4. Go to admin → Time Slots → Add slots for that doctor

---

## Pages
| URL | Description |
|-----|-------------|
| / | Home — featured doctors |
| /doctors/ | Browse all doctors, filter by spec |
| /doctors/<id>/ | Doctor profile + slots |
| /doctors/<id>/book/ | Book appointment (login required) |
| /dashboard/ | Patient's appointment history |
| /register/ | Patient registration |
| /login/ | Login |
| /admin/ | Django admin panel |
