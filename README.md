# Secure Flask Login - Ready to Run (Local or Cloud)

This project is a minimal secure login system using **Flask**, **Bootstrap 5**, and **MongoDB**.
Passwords are hashed with **bcrypt** and **never** shown on pages or logs. Security headers are added by **Flask-Talisman** and basic rate-limiting by **Flask-Limiter**.

How to run locally (quick)

1. Install Python 3.11+ and pip.
2. (Optional but recommended) create virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate    # macOS/Linux
   .venv\Scripts\activate     # Windows PowerShell/CMD
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and edit if needed. By default it uses a local MongoDB instance:
   ```bash
   cp .env.example .env
   ```
5. Start MongoDB locally (or use MongoDB Atlas and set MONGO_URI in .env).
6. Run the app:
   ```bash
   python app.py
   ```
7. Open http://127.0.0.1:5000 in your browser. Register and login.

## Deployment recommendations for the assignment (all free-tier options)
- **Database (SaaS):** MongoDB Atlas (M0 free cluster). Use the connection string as `MONGO_URI`.
- **App hosting (PaaS):** Render.com (free web service) or Railway.app (free tier).
- **Front protection (SaaS):** Cloudflare (Free plan) for SSL/TLS, WAF, rate limiting.

This ZIP is configured to work locally by default. For the assignment, please also include screenshots of deployed app and Cloudflare settings if you deploy to the cloud.

## Notes
- Do **NOT** commit `.env` to public repositories.
- Passwords are stored as bcrypt hashes in MongoDB; never display raw passwords anywhere.
