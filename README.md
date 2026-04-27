<p align="center">
  <img src="https://img.icons8.com/fluency/96/cloud-storage.png" alt="CloudVault Logo" width="96"/>
</p>

<h1 align="center">☁️ CloudVault</h1>

<p align="center">
  <strong>Secure, Self-Destructing File Sharing Platform</strong>
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://www.djangoproject.com/"><img src="https://img.shields.io/badge/Django-4.2+-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django"></a>
  <a href="https://getbootstrap.com/"><img src="https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Bootstrap"></a>
  <a href="#"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License"></a>
</p>

<p align="center">
  <a href="#-live-demo">Live Demo</a> •
  <a href="#-features">Features</a> •
  <a href="#-how-it-works">How It Works</a> •
  <a href="#%EF%B8%8F-tech-stack">Tech Stack</a> •
  <a href="#-setup--installation">Setup</a> •
  <a href="#-deployment">Deployment</a> •
  <a href="#-api-reference">API Reference</a>
</p>

---

## 🌐 Live Demo

> **🔗 Deployed Link:** `<YOUR_DEPLOYED_URL_HERE>`
>
> _Replace the above with your live URL after deploying to Render / Railway / Heroku._

---

## 📖 About

**CloudVault** is a secure, privacy-first file sharing platform built with Django. Files uploaded to CloudVault are assigned a unique UUID access key and automatically self-destruct after being downloaded or when their expiry time is reached. The platform features password protection, intrusion detection, and a sleek dark-mode interface — making it ideal for sharing sensitive documents, credentials, or any file that shouldn't persist on the internet.

This project was developed as a **Mini Project for LP-2 (TE Semester 6)**.

---

## ✨ Features

### 🔐 Security Features

| Feature | Description |
|---------|-------------|
| **UUID Access Keys** | Each file gets a cryptographically unique UUID that cannot be guessed or brute-forced |
| **Password Protection** | Optional SHA-256 hashed password lock — recipient must enter the correct password to download |
| **Intrusion Detection** | 3 wrong password attempts = instant and permanent file deletion |
| **Self-Destructing Files** | Files are permanently deleted from disk after download or when expiry time is reached |
| **No User Accounts** | Zero tracking, zero accounts — complete anonymity for both sender and receiver |

### 📤 Upload Features

| Feature | Description |
|---------|-------------|
| **Drag & Drop Upload** | Intuitive drag-and-drop zone with click-to-browse fallback |
| **Custom Expiry Time** | Choose from 1 hour, 6 hours, 12 hours, 24 hours, 48 hours, or 7 days |
| **Custom Download Limit** | Set 1 to 10 max downloads before the file self-destructs |
| **File Size Validation** | 50 MB max file size enforced on both client-side and server-side |
| **File Type Detection** | Automatic file type icon detection (images, videos, PDFs, archives, etc.) |
| **Upload Progress Bar** | Real-time XHR-based progress bar with percentage tracking |
| **QR Code Generation** | Auto-generated QR code for the UUID — scan to instantly copy the access key |

### 📥 Download Features

| Feature | Description |
|---------|-------------|
| **Live UUID Preview** | Paste a UUID and instantly see file info (name, size, password status) via AJAX |
| **Auto-Download Trigger** | File download starts automatically after successful validation |
| **Manual Download Link** | Fallback link if the browser blocks the auto-download |
| **Password Prompt** | Clean password entry form with remaining attempts counter |
| **Detailed Error States** | Specific error pages for expired, max downloads reached, invalid key, and intrusion detected |

### 📊 Dashboard & UI

| Feature | Description |
|---------|-------------|
| **Real-Time Dashboard** | Live stats: total files, active files, expired, protected, storage used, total downloads |
| **Recent Activity Table** | Privacy-masked filenames with status badges, download progress, and expiry countdown |
| **Animated Landing Page** | Hero section with gradient text, live vault stats, feature cards, and how-it-works guide |
| **About Page** | Security features grid, 3-step timeline, and tech stack showcase |
| **Dark Glassmorphism UI** | Premium dark theme with animated gradient backgrounds, Inter font, and micro-animations |
| **Fully Responsive** | Works seamlessly on desktop, tablet, and mobile devices |
| **Django Admin Panel** | Full admin interface with search, filters, and file management |

---

## 🔄 How It Works

```
┌──────────────┐     ┌──────────────────┐     ┌──────────────────┐
│   1. UPLOAD  │────▶│   2. SHARE KEY   │────▶│  3. SELF-DESTRUCT│
│              │     │                  │     │                  │
│ • Select file│     │ • Get UUID key   │     │ • File downloaded│
│ • Set expiry │     │ • Get QR code    │     │   OR time expires│
│ • Set password│    │ • Share with     │     │ • File deleted   │
│ • Set max DLs│     │   recipient      │     │   from disk      │
└──────────────┘     └──────────────────┘     └──────────────────┘
```

### Detailed Flow:

1. **Upload**: User drags & drops a file, optionally sets a password, chooses expiry time (1h–7d), and sets a download limit (1–10).

2. **UUID Generation**: Server generates a unique UUID v4 access key, stores the file securely, and returns the key + QR code.

3. **Share**: Uploader shares the UUID (or QR code) with the intended recipient through any communication channel.

4. **Access**: Recipient enters the UUID on the download page. If password-protected, they must also enter the correct password.

5. **Intrusion Detection**: If 3 wrong passwords are entered, the file is immediately and permanently deleted.

6. **Self-Destruct**: After the file is downloaded (up to the max download limit) or when the expiry time passes, the file is permanently deleted from both the database and the filesystem.

---

## 🛡️ Security Architecture

```
┌─────────────────────────────────────────────┐
│              SECURITY LAYERS                │
├─────────────────────────────────────────────┤
│                                             │
│  Layer 1: UUID v4 Access Key                │
│  ├── 122 bits of randomness                 │
│  └── Impossible to guess/brute-force        │
│                                             │
│  Layer 2: Password Protection (Optional)    │
│  ├── SHA-256 hashed (never stored plain)    │
│  └── 3-attempt limit before deletion        │
│                                             │
│  Layer 3: Time-Based Expiry                 │
│  ├── Configurable: 1h to 7 days             │
│  └── Auto-cleanup of expired files          │
│                                             │
│  Layer 4: Download Count Limit              │
│  ├── Configurable: 1 to 10 downloads        │
│  └── File deleted when limit reached        │
│                                             │
│  Layer 5: Intrusion Detection               │
│  ├── Tracks wrong access attempts           │
│  └── 3 failures = permanent deletion        │
│                                             │
│  Layer 6: Permanent Deletion                │
│  ├── Removed from database                  │
│  └── Removed from filesystem (no recovery)  │
│                                             │
└─────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.10+** | Backend programming language |
| **Django 4.2+** | Web framework |
| **SQLite** | Database (lightweight, zero-config) |
| **Bootstrap 5.3** | Responsive UI framework |
| **JavaScript (Vanilla)** | Client-side interactivity (XHR uploads, AJAX preview, QR) |
| **Font Awesome 6** | Icon library |
| **Google Fonts (Inter)** | Typography |
| **QRCode.js** | Client-side QR code generation |
| **WhiteNoise** | Static file serving in production |
| **Gunicorn** | Production WSGI server |

---

## 🚀 Setup & Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git

### Local Development Setup

```bash
# 1. Clone the repository
git clone https://github.com/vedant27-lab/CloudVault.git
cd CloudVault

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Navigate to the Django project
cd vault

# 6. Run database migrations
python manage.py migrate

# 7. Create a superuser (for admin panel)
python manage.py createsuperuser

# 8. Start the development server
python manage.py runserver
```

### Access the Application

| URL | Page |
|-----|------|
| `http://127.0.0.1:8000/` | Landing Page |
| `http://127.0.0.1:8000/upload/` | Upload File |
| `http://127.0.0.1:8000/download/` | Access / Download File |
| `http://127.0.0.1:8000/dashboard/` | Vault Dashboard |
| `http://127.0.0.1:8000/about/` | About / How It Works |
| `http://127.0.0.1:8000/admin/` | Django Admin Panel |

---

## 🌍 Deployment

### Environment Variables

Set the following environment variables in your hosting platform:

| Variable | Example Value | Required |
|----------|---------------|----------|
| `DJANGO_SECRET_KEY` | _(generate a random key — see below)_ | ✅ Yes |
| `DJANGO_DEBUG` | `False` | ✅ Yes |
| `DJANGO_ALLOWED_HOSTS` | `your-app.onrender.com` | ✅ Yes |
| `DJANGO_CSRF_TRUSTED` | `https://your-app.onrender.com` | ✅ Yes |

**Generate a secret key:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Deploy on Render (Recommended — Free Tier)

1. Push your code to GitHub
2. Go to [render.com](https://render.com) → **New** → **Web Service**
3. Connect your GitHub repository
4. Configure:
   - **Build Command:** `bash build.sh`
   - **Start Command:** `cd vault && gunicorn vault.wsgi:application --bind 0.0.0.0:$PORT`
5. Add the environment variables listed above
6. Click **Deploy** 🚀

### Deploy on Railway

1. Push your code to GitHub
2. Go to [railway.app](https://railway.app) → **New Project** → **Deploy from GitHub**
3. Add environment variables
4. Railway auto-detects the `Procfile` and deploys

### Deploy on Heroku

```bash
heroku create your-app-name
heroku config:set DJANGO_SECRET_KEY="your-secret-key"
heroku config:set DJANGO_DEBUG="False"
heroku config:set DJANGO_ALLOWED_HOSTS="your-app-name.herokuapp.com"
heroku config:set DJANGO_CSRF_TRUSTED="https://your-app-name.herokuapp.com"
git push heroku master
```

---

## 📡 API Reference

### Check UUID (AJAX)

```
POST /api/check-uuid/
```

**Request Body:**
| Parameter | Type | Description |
|-----------|------|-------------|
| `uuid` | `string` | The UUID access key to check |

**Success Response (200):**
```json
{
  "exists": true,
  "name": "document.pdf",
  "size": "2.5 MB",
  "needs_password": true,
  "time_remaining": "23h 45m",
  "downloads_left": 1
}
```

**Not Found Response (200):**
```json
{
  "exists": false
}
```

### Cleanup Expired Files

```
GET /api/cleanup/
```

**Response (200):**
```json
{
  "deleted": 3
}
```

> 💡 **Tip:** Set up a cron job to call `/api/cleanup/` periodically to automatically remove expired files from storage.

---

## 📁 Project Structure

```
CloudVault/
├── vault/                      # Django project root
│   ├── vault/                  # Project settings
│   │   ├── settings.py         # Configuration (env var support)
│   │   ├── urls.py             # Root URL routing
│   │   ├── wsgi.py             # WSGI entry point
│   │   └── asgi.py             # ASGI entry point
│   ├── files/                  # Main application
│   │   ├── models.py           # File model (UUID, password, expiry, etc.)
│   │   ├── views.py            # Upload, download, dashboard, about views
│   │   ├── urls.py             # App URL routing
│   │   ├── admin.py            # Admin panel registration
│   │   └── migrations/         # Database migrations
│   ├── templates/              # HTML templates
│   │   ├── base.html           # Base layout (dark glassmorphism theme)
│   │   ├── home.html           # Landing page with hero section
│   │   ├── upload.html         # Upload form with drag & drop
│   │   ├── download.html       # Download with UUID input & password
│   │   ├── dashboard.html      # Live statistics dashboard
│   │   └── about.html          # How it works + security info
│   ├── media/uploads/          # Uploaded files (gitignored)
│   ├── db.sqlite3              # SQLite database
│   └── manage.py               # Django management script
├── requirements.txt            # Python dependencies
├── Procfile                    # Gunicorn process file
├── build.sh                    # Build script for deployment
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

---

## 👥 Contributors

- **Vedant** — Full Stack Development

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>Built with ❤️ using Django & Bootstrap</strong><br>
  <sub>☁️ CloudVault — Your files, your control. Zero trace left behind.</sub>
</p>
