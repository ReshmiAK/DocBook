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

## Setup Instructions (local)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set environment variables
Nothing is required to run locally — with no `DATABASE_URL` set, it uses a local `db.sqlite3` file automatically. To match production more closely, or to enable Django's debug pages:
```bash
export DJANGO_DEBUG=true
# optional: export DATABASE_URL=postgres://user:password@localhost:5432/docbook_db
```
(On Windows PowerShell: `$env:DJANGO_DEBUG = "true"`.)

### 3. Run migrations
```bash
python manage.py migrate
```

### 4. Create admin user
```bash
python manage.py createsuperuser
```

### 5. Run the server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

---

## Deploying (Render)

This repo includes a `render.yaml` blueprint that provisions a free Postgres database and the web
service together, with `DATABASE_URL` and a random `DJANGO_SECRET_KEY` wired in automatically.

1. Push your changes to GitHub (already done if you're reading this from the repo).
2. In the Render dashboard: **New +** → **Blueprint** → pick this repo → **Apply**.
3. Once it deploys, open a shell for the `docbook` service (or run it locally against the same
   `DATABASE_URL`) and create the first admin user:
   ```bash
   python manage.py createsuperuser
   ```

Environment variables you can override (all optional — see `render.yaml` for the defaults):
| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | Django's secret key. Render generates a random one for you. |
| `DJANGO_DEBUG` | `true`/`false`. Keep `false` in production. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames. Render's own hostname is added automatically. |
| `DATABASE_URL` | Set automatically from the attached Postgres database. |

Doctor profile photos are stored on local disk (`MEDIA_ROOT`), which Render wipes on every deploy —
fine for testing, but swap in Cloudinary/S3 before relying on uploaded photos surviving a redeploy.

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
