# SETUP & DEPLOYMENT GUIDE

## Quick Setup for Windows

### 1. Install Python
- Download Python 3.11+ from https://www.python.org
- During installation, **check "Add Python to PATH"**
- Verify installation:
  ```bash
  python --version
  pip --version
  ```

### 2. Navigate to Project Directory
```bash
cd C:\Users\jyoti\OneDrive\Desktop\Bajaj
```

### 3. Create Virtual Environment
```bash
python -m venv venv
```

### 4. Activate Virtual Environment
```bash
# Windows Command Prompt:
venv\Scripts\activate

# Windows PowerShell:
venv\Scripts\Activate.ps1
```

You should see `(venv)` in your terminal prompt.

### 5. Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0
- Flask-CORS 4.0.0
- python-dotenv 1.0.0
- google-generativeai 0.3.0
- Werkzeug 3.0.1
- gunicorn 21.2.0

### 6. Get Gemini API Key
1. Open https://aistudio.google.com
2. Click Sign In (use your Google account)
3. Click "Get API Key" button
4. Click "Create API key in new project"
5. Copy the generated API key

### 7. Configure Environment
1. Open `.env` file in the Bajaj folder
2. Fill in your details:
   ```env
   OFFICIAL_EMAIL=your_chitkara_email@chitkara.edu.in
   GEMINI_API_KEY=paste_your_key_here
   PORT=5000
   DEBUG=False
   ```
3. Save the file

### 8. Run the Application
```bash
python bajaj.py
```

You should see:
```
WARNING in app.run() is not recommended when using a production WSGI server.
 * Running on http://127.0.0.1:5000
```

### 9. Test the API
Open a new terminal (keep the Flask app running) and run:

**Option A: Using Python test script**
```bash
python test_api.py
```

**Option B: Using PowerShell/CMD**
```bash
# Test health check
curl http://localhost:5000/health

# Test fibonacci
curl -X POST http://localhost:5000/bfhl `
  -H "Content-Type: application/json" `
  -d '{"fibonacci": 7}'
```

**Option C: Using Postman**
1. Download Postman from https://www.postman.com
2. Import `postman_collection.json`
3. Set variable `base_url` to `http://localhost:5000`
4. Send requests

---

## Deployment to Vercel

### Prerequisites
- GitHub account
- Vercel account (free)
- Project pushed to GitHub (public repository)

### Steps

1. **Create GitHub Repository**
   ```bash
   cd C:\Users\jyoti\OneDrive\Desktop\Bajaj
   git init
   git add .
   git commit -m "Initial commit - BFHL API"
   git remote add origin https://github.com/YOUR_USERNAME/bfhl-api.git
   git push -u origin main
   ```

2. **Go to Vercel**
   - Visit https://vercel.com
   - Sign in with GitHub
   - Click "New Project"
   - Select your `bfhl-api` repository
   - Click "Import"

3. **Configure Environment Variables**
   - In Vercel dashboard, go to "Settings" > "Environment Variables"
   - Add:
     - Key: `OFFICIAL_EMAIL` | Value: `your_email@chitkara.edu.in`
     - Key: `GEMINI_API_KEY` | Value: `your_api_key`
   - Click "Save"

4. **Deploy**
   - Click "Deploy" button
   - Wait for deployment (2-3 minutes)
   - Get your public URL

5. **Test**
   ```bash
   curl https://your-project.vercel.app/health
   ```

---

## Deployment to Railway

### Prerequisites
- GitHub account
- Railway account (https://railway.app - free tier available)

### Steps

1. **Push to GitHub** (if not done)
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Connect Railway to GitHub**
   - Visit https://railway.app
   - Click "New Project"
   - Select "Deploy from GitHub"
   - Authorize Railway to access GitHub

3. **Select Repository**
   - Choose your `bfhl-api` repository
   - Click "Deploy Now"

4. **Add Environment Variables**
   - In Railway dashboard, go to "Variables"
   - Add:
     - `OFFICIAL_EMAIL` = `your_email@chitkara.edu.in`
     - `GEMINI_API_KEY` = `your_api_key`
   - Click "Deploy"

5. **Get Public Domain**
   - Visit "Networking" tab
   - Find your public domain
   - Copy the URL

6. **Test**
   ```bash
   curl https://your-railway-app.up.railway.app/health
   ```

---

## Deployment to Render

### Prerequisites
- GitHub account
- Render account (https://render.com - free tier)

### Steps

1. **Push to GitHub** (if not done)
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Create Render Service**
   - Visit https://render.com
   - Click "New +" > "Web Service"
   - Connect GitHub account
   - Select your repository

3. **Configure Service**
   - **Name**: bfhl-api
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn bajaj:app`
   - **Free Plan**: Select "Free"

4. **Add Environment Variables**
   - Click "Add Environment Variables"
   - Add:
     - `OFFICIAL_EMAIL` = `your_email@chitkara.edu.in`
     - `GEMINI_API_KEY` = `your_api_key`

5. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment (3-5 minutes)
   - Get your service URL

6. **Test**
   ```bash
   curl https://bfhl-api.onrender.com/health
   ```

---

## Testing Locally with ngrok (Temporary)

### Prerequisites
- ngrok account (free at https://ngrok.com)

### Steps

1. **Install ngrok**
   ```bash
   pip install pyngrok
   ```

2. **Get ngrok Auth Token**
   - Visit https://dashboard.ngrok.com/auth
   - Copy your Auth Token

3. **Setup ngrok**
   ```bash
   ngrok config add-authtoken YOUR_AUTH_TOKEN
   ```

4. **Start Flask App**
   ```bash
   python bajaj.py
   ```

5. **In Another Terminal, Start ngrok**
   ```bash
   ngrok http 5000
   ```

6. **Get Public URL**
   - Copy the URL shown: `https://xxxx-xxx-xxx.ngrok.io`

7. **Test**
   ```bash
   curl https://xxxx-xxx-xxx.ngrok.io/health
   ```

**Note:** ngrok URLs expire and require local server to keep running.

---

## Troubleshooting

### Port Already in Use
```bash
# Kill process using port 5000 (Windows PowerShell)
Stop-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess -Force

# Or use a different port
$env:PORT=5001
python bajaj.py
```

### Module Not Found Error
```bash
# Make sure virtual environment is activated
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt -U
```

### Gemini API Key Error
- Verify API key in `.env` file
- Check if API key is correct at https://aistudio.google.com
- Ensure no extra spaces in the key

### CORS Error in Browser
- The app already has CORS enabled
- Check if requests are from different domains
- Verify `Content-Type: application/json` header

### Connection Refused Error
- Make sure Flask app is running: `python bajaj.py`
- Check if using correct port (default 5000)
- Verify firewall isn't blocking the port

---

## Development Tips

### Debug Mode
```bash
# In .env, set:
DEBUG=True

# Then run
python bajaj.py
```

This enables auto-reload on code changes.

### Logging
Logs are printed to console for debugging.

### Code Format & Style
```bash
# Format code (optional)
pip install black
black bajaj.py
```

---

## Project Structure Check

Verify all files are in place:
```
Bajaj/
├── bajaj.py                  # Main application
├── requirements.txt          # Dependencies
├── .env                      # Environment variables (your config)
├── .env.example              # Template
├── .gitignore               # Git ignore rules
├── Procfile                 # Deployment config
├── runtime.txt              # Python version
├── README.md                # Documentation
├── test_api.py              # Python test suite
├── test_api.bat             # Windows test script
├── test_api.sh              # Bash test script
└── postman_collection.json  # Postman tests
```

---

## Verify Installation

Run this after setup to verify everything works:

```bash
# Activate venv
venv\Scripts\activate

# Check Python
python --version

# Check pip packages
pip list

# Run tests
python test_api.py
```

---

## Next Steps

1. Setup GitHub repository (make it public)
2. Get Gemini API key
3. Update `.env` with your credentials
4. Test locally with `python test_api.py`
5. Deploy to Vercel/Railway/Render
6. Share deployed URL

For issues, check:
- `.env` file configuration
- API key validity
- Port not in use
- Requirements installed: `pip install -r requirements.txt`
