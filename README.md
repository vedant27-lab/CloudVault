# 🔐 Secure Cloud Vault - Ephemeral Access & Intrusion Detection

A **professional Django-based secure file sharing platform** with automatic self-destruction, unique UUID-based access, and intelligent intrusion detection.

## 🎯 Project Overview

**Secure Cloud Vault** is a mini-project designed for secure, temporary file sharing with cutting-edge security features:

- ✅ **End-to-End Security**: Files are protected with unique UUIDs
- ✅ **Ephemeral Access**: Single-use downloads with automatic self-destruction
- ✅ **Auto-Expiry**: Files expire after 24 hours
- ✅ **Intrusion Detection**: Files auto-delete after 3 failed access attempts
- ✅ **Download Limit**: Each file can only be downloaded once
- ✅ **Professional UI**: Modern, responsive design with Bootstrap 5 + Custom CSS
- ✅ **Mobile-Friendly**: Fully responsive across all devices

## 📋 Features

### **Upload Section**
- 🎯 Drag-and-drop file upload
- 📊 Real-time upload progress bar
- 🔑 UUID-based secure sharing
- 📋 Copy-to-clipboard functionality
- ⏰ Automatic expiry time display
- 🔒 Security badges and warnings

### **Download Section**
- 🔓 UUID-based file access
- ❌ Intelligent error handling
- ⏳ Expiry detection
- 🛡️ Intrusion detection alerts
- 📱 Responsive access interface
- 🎨 Beautiful error pages

### **Security Features**
- 🔐 Unique UUID per file
- 🕐 24-hour automatic expiry
- ⚡ Single-use downloads (auto-delete)
- 🚨 Intrusion detection (3 wrong attempts = auto-delete)
- 🔒 CSRF protection (Django built-in)

### **UI/UX Features**
- 🎨 Modern gradient design
- 🌈 Professional color scheme
- ⚡ Smooth animations & transitions
- 📱 Mobile-first responsive design
- 🎯 Intuitive navigation
- 🔔 Toast notifications
- ♿ Accessible design

## 🚀 Tech Stack

- **Backend**: Django 6.0+
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome 6.4
- **Database**: SQLite (default)
- **JavaScript**: Vanilla JS (no frameworks)

## 📦 Installation & Setup

### Prerequisites
```bash
Python 3.8+
pip
Virtual Environment
```

### Step 1: Clone/Download Project
```bash
cd cloudVault
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate      # On macOS/Linux
```

### Step 3: Install Dependencies
```bash
pip install django
```

### Step 4: Database Setup
```bash
cd vault
python manage.py migrate
```

### Step 5: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### Step 6: Run Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

## 📂 Project Structure

```
cloudVault/
├── vault/                          # Django project
│   ├── files/                      # Main app
│   │   ├── migrations/
│   │   ├── models.py               # File model with UUID, expiry, etc.
│   │   ├── views.py                # Upload/Download logic
│   │   ├── urls.py                 # URL routing
│   │   └── admin.py
│   ├── templates/
│   │   ├── base.html               # Base template (navbar, styling)
│   │   ├── upload.html             # Upload page
│   │   └── download.html           # Download page
│   ├── vault/
│   │   ├── settings.py             # Django settings
│   │   ├── urls.py                 # Main URL configuration
│   │   └── wsgi.py
│   ├── manage.py
│   └── db.sqlite3                  # Database
└── README.md                       # This file
```

## 🎨 Template Structure

### base.html
- Responsive navbar with brand and navigation
- Professional styling with gradient background
- Bootstrap 5 integration
- Font Awesome icons
- Reusable card components
- Toast notification system
- Copy-to-clipboard functionality

### upload.html
- Extends base.html
- Drag-and-drop file upload zone
- File selection display with size
- Upload progress bar
- UUID display with copy button
- Expiry time information
- Security warnings
- Features showcase

### download.html
- Extends base.html
- UUID input field with validation
- Error handling (expired, invalid, intrusion, max downloads)
- Success page with warnings
- Security information cards
- Responsive design

## 💻 Usage

### Uploading a File

1. Click **"Upload"** or go to `/upload/`
2. Drag-and-drop a file or click to browse
3. Click **"Upload Securely"**
4. Copy the UUID (access key)
5. Share the UUID with others securely

### Downloading a File

1. Click **"Access"** or go to `/download/`
2. Paste the UUID you received
3. Click **"Access File"**
4. File downloads automatically
5. File is permanently deleted after download

## 🔐 Security Features Explained

### UUID-Based Access
- Each file gets a unique UUID
- No file is directly accessible via URL
- Only valid UUIDs can retrieve files

### Automatic Expiry
- Files expire after 24 hours
- Expired files are automatically deleted
- Check expiry time before downloading

### Single-Use Downloads
- Each file can only be downloaded once
- File auto-deletes after first access
- Protects against unauthorized sharing

### Intrusion Detection
- System tracks wrong UUID attempts
- After 3 failed attempts, file is deleted
- Protects against brute-force attacks

## 🎯 Model Structure

```python
class File(models.Model):
    file = models.FileField(upload_to='uploads/')
    uuid = models.UUIDField(default=uuid.uuid4, editable=False)
    expiry_time = models.DateTimeField(null=True, blank=True)
    download_count = models.IntegerField(default=0)
    max_downloads = models.IntegerField(default=1)
    wrong_attempts = models.IntegerField(default=0)
```

## 🎨 Customization

### Change Expiry Time
Edit [vault/files/views.py](vault/files/views.py#L16):
```python
expiry_time = timezone.now() + timedelta(hours=24)  # Change 24 to desired hours
```

### Change Color Scheme
Edit `base.html` CSS variables:
```css
:root {
    --primary-color: #667eea;      /* Main brand color */
    --secondary-color: #764ba2;    /* Secondary color */
    --success-color: #48bb78;      /* Success color */
    /* ... */
}
```

### Change Max Download Attempts
Edit [vault/files/models.py](vault/files/models.py):
```python
# Change the hardcoded 3 to desired attempts
if obj.wrong_attempts >= 3:
```

## 📊 Error Handling

| Error | Message | Action |
|-------|---------|--------|
| **Invalid UUID** | UUID not found | Try again with correct key |
| **File Expired** | File no longer available | File was auto-deleted after 24 hours |
| **Max Downloads** | Download limit reached | File was already downloaded |
| **Intrusion Detected** | Too many failed attempts | File deleted for security |

## 🚀 Deployment

### Using Heroku
```bash
pip freeze > requirements.txt
git push heroku main
```

### Using PythonAnywhere
1. Upload files to PythonAnywhere
2. Set up virtual environment
3. Configure web app
4. Enable HTTPS

### Using AWS/Azure
1. Set up EC2/App Service
2. Install Python and Django
3. Configure database
4. Set up SSL certificate

## 📈 Future Enhancements

- [ ] Multiple file uploads
- [ ] Batch download (ZIP)
- [ ] File preview
- [ ] Download history
- [ ] User authentication
- [ ] Custom expiry time selection
- [ ] File encryption
- [ ] Email notifications
- [ ] QR code sharing
- [ ] API endpoints

## 🐛 Troubleshooting

### Files not uploading
- Check upload directory permissions
- Ensure MEDIA_ROOT is configured
- Check available disk space

### UUID not found
- Verify UUID spelling (copy-paste recommended)
- Check if file has expired
- Ensure file exists in database

### Static files not loading
```bash
python manage.py collectstatic
```

## 📝 License

This project is created for educational purposes. Feel free to use and modify!

## 👨‍💻 Author

Created as a **TE Semester 6 Mini Project** for LP-2 course.

**Subject**: Secure Cloud Vault with Ephemeral Access and Intrusion Detection

## 🙏 Acknowledgments

- Django Documentation
- Bootstrap 5
- Font Awesome Icons
- Modern Web Development Best Practices

---

**Made with ❤️ for secure file sharing**

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django/Bootstrap documentation
3. Verify all files are properly created

---

**Last Updated**: April 2024
**Version**: 1.0.0

