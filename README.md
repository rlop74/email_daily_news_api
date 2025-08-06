# 📧 Daily News Email App

A Python app that fetches the latest **TechCrunch** articles via [NewsAPI](https://newsapi.org) and emails them as a daily digest.  
Deployed on **PythonAnywhere** with scheduled tasks for automation.

---

## 📧 Example Output
Subject: Today's News

🔹 Google announces new AI feature
The new release improves...
READ MORE: https://techcrunch.com/article-link

🔹 Microsoft expands Azure services
Azure is adding new...
READ MORE: https://techcrunch.com/another-link

---

## ⚙️ Setup & Usage

### 1. Clone this repo
```bash
git clone https://github.com/rlop74/email_daily_news_api.git
cd email_daily_news_api

### 2. Install dependencies
```bash
pip install requests
```

### 3. Set environment variables
Configure your NewsAPI key and Gmail app password.

Linux / Mac:
```bash
export NEWS_API="your_newsapi_key"
export EMAIL_DAILY_NEWS_PASSWORD="your_gmail_app_password"
```

Windows (PowerShell):
```powershell
setx NEWS_API "your_newsapi_key"
setx EMAIL_DAILY_NEWS_PASSWORD "your_gmail_app_password"
```

### 4. Run the app
```bash
python main.py
```

You’ll receive an email digest with the latest TechCrunch headlines.

---

# 📂 Project Structure
```bash
email_daily_news_api/
│── main.py          # Fetches news & builds email body
│── send_email.py    # Sends email using Gmail SMTP
│── README.md        # Documentation
│── .gitignore       # Ignore cache and secrets
│── __pycache__/     # Python cache files
```

---

# 📅 Deployment (PythonAnywhere)
1. Upload the project files
2. Set environment variables in the Bash console
3. Add a Scheduled Task →
```bash
python3.10 /home/username/email_daily_news_api/main.py
```
4. The script runs daily and emails the latest news 🎉

---

# 🔐 Security Notes
Never hardcode secrets — use environment variables.
If an API key or password is leaked, rotate it immediately.
