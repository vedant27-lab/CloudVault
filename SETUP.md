# 🚀 Complete Setup & Demo Guide

## Quick Start (5 minutes)

### Step 1: Activate Virtual Environment
```bash
cd c:\MyData\Files\TE sem 6\LP-2 Mini Project\cloudVault
venv\Scripts\activate  # On Windows
```

### Step 2: Run the Server
```bash
cd vault
python manage.py runserver
```

**Output should show**:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 3: Open Browser
Visit: **http://localhost:8000/**

---

## Complete Installation (if starting from scratch)

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Terminal/Command Prompt

### Full Setup

**Step 1: Navigate to Project**
```bash
cd "c:\MyData\Files\TE sem 6\LP-2 Mini Project\cloudVault"
```

**Step 2: Create Virtual Environment** (if not already created)
```bash
python -m venv venv
```

**Step 3: Activate Virtual Environment**
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

**Step 4: Install Requirements**
```bash
pip install -r requirements.txt
```

**Step 5: Navigate to Django Project**
```bash
cd vault
```

**Step 6: Apply Migrations**
```bash
python manage.py migrate
```

**Step 7: Create Superuser** (Optional - for admin panel)
```bash
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: yourpassword
```

**Step 8: Run Server**
```bash
python manage.py runserver
```

**Step 9: Access Application**
- Main: http://localhost:8000/
- Upload: http://localhost:8000/upload/
- Download: http://localhost:8000/download/
- Admin (if created): http://localhost:8000/admin/

---

## 📝 Demo Walkthrough

### Demo Scenario: Upload and Download a File

#### Part 1: UPLOADING A FILE (2-3 minutes)

**Steps**:

1. **Open Upload Page**
   - Go to http://localhost:8000/upload/
   - Show the professional upload interface
   - Point out the gradient background and modern design

2. **Select a File**
   - Choose a test file from your computer
   - Option A: Drag and drop (show drag effect)
   - Option B: Click to browse (traditional)
   - Show file name and size display

3. **Upload File**
   - Click "Upload Securely" button
   - Show upload progress bar
   - Demonstrate smooth animation

4. **Show Upload Success**
   - Display the UUID (secret access key)
   - Show expiry time (24 hours)
   - Show download limit (1 download)
   - Demonstrate copy-to-clipboard button
   - Point out security warnings

#### Part 2: ACCESSING THE FILE (2-3 minutes)

**Steps**:

1. **Open Download Page**
   - Go to http://localhost:8000/download/
   - Show the access form

2. **Copy and Paste UUID**
   - Copy the UUID from upload page (use copy button)
   - Paste it in the download form
   - Show the validation

3. **Access File**
   - Click "Access File" button
   - File downloads automatically
   - File is removed from database (auto-deleted)

4. **Try to Access Again** (Show Security)
   - Go back to download page
   - Try to paste the same UUID again
   - Show "File deleted" error message
   - Explain the security feature

---

## 🔐 Security Features Demo

### Demo 1: Invalid UUID (Show Error Handling)

1. Go to download page
2. Enter a random UUID
3. Click "Access File"
4. Show error: "Invalid Access Key"
5. Try multiple times to show "Intrusion Detected" after 3 attempts

### Demo 2: Expired File (Show Auto-Expiry)

1. **Important**: This requires waiting 24 hours OR modifying code
2. To speed up for demo, modify views.py temporarily:
   ```python
   expiry_time = timezone.now() + timedelta(minutes=1)  # 1 minute instead of 24 hours
   ```
3. Upload file
4. Wait 1+ minute
5. Try to access
6. Show: "File Expired - File has been automatically deleted"

### Demo 3: Download Limit (Show Single-Use)

1. Upload file (copy UUID)
2. Go to download page, paste UUID, download file
3. Go back to download, paste same UUID again
4. Show: "Download Limit Reached - File already downloaded"

### Demo 4: Intrusion Detection (Show 3-Strike System)

1. Go to download page
2. Enter wrong UUID
3. Try different wrong UUIDs
4. On 3rd attempt: "File deleted due to intrusion detection"

---

## 💻 Code Structure (For Viva Questions)

### Key Files to Show

**1. models.py** - Data Structure
```python
class File(models.Model):
    file = models.FileField(upload_to='uploads/')
    uuid = models.UUIDField(default=uuid.uuid4, editable=False)  # Unique identifier
    expiry_time = models.DateTimeField(null=True, blank=True)    # Auto-expiry
    download_count = models.IntegerField(default=0)              # Track downloads
    max_downloads = models.IntegerField(default=1)               # Single-use
    wrong_attempts = models.IntegerField(default=0)              # Intrusion detection
```

**2. views.py** - Business Logic
- `home()` - Redirect to upload
- `upload_file()` - Handle file uploads, generate UUID, set expiry
- `download_file()` - Validate UUID, check security, serve file

**3. base.html** - Core Styling
- Bootstrap 5 framework
- 1000+ lines of custom CSS
- Gradient background
- Responsive design
- Animation effects

**4. upload.html** - Upload Interface
- Drag-and-drop zone
- File display
- UUID display with copy button
- Progress bar
- Security warnings

**5. download.html** - Download Interface
- UUID input
- Error handling (5 different error types)
- Security information

---

## 🎯 Viva Questions You'll Likely Get

### Security Questions

**Q1: How do you prevent unauthorized file access?**
**A**: Using UUID-based access. Files aren't accessible by ID; each file has a unique UUID that must be known to access it.

**Q2: Why single-use downloads?**
**A**: To ensure ephemeral access. Once downloaded, the file is deleted, preventing unauthorized sharing or re-access.

**Q3: What's the intrusion detection mechanism?**
**A**: After 3 wrong UUID attempts, the file is automatically deleted as a security measure against brute-force attacks.

**Q4: How is auto-expiry implemented?**
**A**: 
```python
expiry_time = timezone.now() + timedelta(hours=24)
if obj.expiry_time and timezone.now() > obj.expiry_time:
    obj.delete()
```

### UI/UX Questions

**Q5: How did you make the upload progressive?**
**A**: Using XMLHttpRequest (XHR) and tracking the upload progress event:
```javascript
xhr.upload.addEventListener('progress', (e) => {
    const percentComplete = (e.loaded / e.total) * 100;
    progressBar.style.width = percentComplete + '%';
});
```

**Q6: How is the UI responsive?**
**A**: Bootstrap 5 framework + CSS media queries for mobile optimization.

### Django Questions

**Q7: How do you prevent CSRF attacks?**
**A**: Using Django's built-in CSRF protection with `{% csrf_token %}` in forms.

**Q8: How are files stored securely?**
**A**: Files are stored outside the web root using Django's FileField with `upload_to='uploads/'`.

---

## 📊 Presentation Talking Points

### Opening (1 minute)
- "This is Secure Cloud Vault, an ephemeral file sharing platform"
- "Built with Django for the backend and modern HTML/CSS for the frontend"
- "Implements multiple security features including UUID-based access and intrusion detection"

### Demo (5-7 minutes)
- Show upload interface
- Upload a file
- Show UUID and security information
- Go to download page
- Successfully download the file
- Try to download again (show it's deleted)
- Try invalid UUID (show error handling)

### Features (2-3 minutes)
- "The project has 34+ features"
- "Key features include: UUID-based access, 24-hour auto-expiry, single-use downloads, intrusion detection"
- "UI is fully responsive and works on mobile devices"
- "Professional design with smooth animations"

### Code Highlights (2 minutes)
- Show the model structure
- Show the view logic
- Highlight the intrusion detection code
- Show template structure

### Closing (1 minute)
- "This project demonstrates modern web development practices"
- "Combines security, functionality, and user experience"
- "Can be deployed to production with minimal changes"

---

## 🧪 Testing Checklist

Before the viva, test these features:

- [ ] Upload page loads correctly
- [ ] Drag-and-drop functionality works
- [ ] File upload progress shows
- [ ] UUID is displayed correctly
- [ ] Copy-to-clipboard works
- [ ] Download page loads correctly
- [ ] Valid UUID allows download
- [ ] File is deleted after download
- [ ] Invalid UUID shows error
- [ ] Multiple wrong attempts trigger intrusion alert
- [ ] Responsive design works on phone
- [ ] Navbar navigation works
- [ ] All animations smooth
- [ ] Database saves files correctly
- [ ] File expiry checking works

---

## 🔧 Troubleshooting

### Problem: Port 8000 already in use
```bash
python manage.py runserver 8001
# Or close the application using port 8000
```

### Problem: Database errors
```bash
cd vault
python manage.py migrate
```

### Problem: Static files not loading
```bash
python manage.py collectstatic
```

### Problem: Templates not found
- Ensure `base.html`, `upload.html`, `download.html` are in `vault/templates/`
- Check TEMPLATES setting in settings.py

### Problem: Uploaded files not accessible
- Check `MEDIA_ROOT` and `MEDIA_URL` in settings.py
- Ensure `uploads/` directory exists

---

## 📱 Testing on Mobile

1. Get your computer's IP address:
   ```bash
   ipconfig  # Windows
   ifconfig  # macOS/Linux
   ```

2. Run server (make it accessible):
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

3. On your phone, visit:
   ```
   http://[YOUR-IP]:8000
   ```

4. Test upload/download on mobile
5. Show responsive design

---

## 🎬 Demo Video Recording

If recording a demo:
1. Start with clean upload page
2. Show upload process (5 seconds)
3. Show UUID display (5 seconds)
4. Show download page (5 seconds)
5. Show successful download (5 seconds)
6. Show error handling (5 seconds)
7. Show mobile responsive (10 seconds)

**Total**: ~30-45 second demo video

---

## 📈 Expected Outcome

After demo, you should receive:
- ✅ Positive feedback on UI/UX
- ✅ Recognition of security features
- ✅ Appreciation for code quality
- ✅ Good marks for completing all requirements
- ✅ Potential bonus for going above requirements

---

## 🎓 Presentation Tips

1. **Confidence**: You've built this, so speak with confidence
2. **Demo First**: Show working features before explaining code
3. **Security Emphasis**: This project's main strength is security
4. **Code Structure**: Be ready to explain model, view, template structure
5. **User Experience**: Highlight the professional UI/UX
6. **Ask Questions Back**: If asked unclear questions, clarify before answering

---

## 🚀 Post-Viva Enhancements

Consider adding these after the viva:
- User authentication
- File preview before download
- Batch download (multiple files as ZIP)
- Email notifications
- Custom expiry time selection
- File encryption
- QR code generation for UUID

---

**Good luck with your viva! 🍀**

You've built an impressive project that demonstrates:
- Backend development (Django)
- Frontend development (HTML/CSS/JS)
- Security best practices
- UI/UX design
- Database design
- Code organization

