# DineBoard

DineBoard is a Django-based web application with an API designed to support digital menu cards, categories, offers, and dining dashboard features.

## Tech Stack
- **Backend:** Python (Django, Django REST Framework)
- **Database:** SQLite (default) / PostgreSQL / MySQL
- **Authentication:** JWT (JSON Web Tokens)
- **Other Key Packages:** Pillow (Image uploading), django-cors-headers, python-dotenv

---

## Getting Started

### Prerequisites
Make sure you have Python 3.10+ installed on your system.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/DineBoard.git
   cd DineBoard
   ```

2. **Create a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables Configuration:**
   Copy the template environment file to `.env`:
   ```bash
   cp .env.example .env
   # Or on Windows PowerShell:
   Copy-Item .env.example .env
   ```
   Open the `.env` file and customize your settings, such as generating a custom `SECRET_KEY`.

5. **Run Migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Create a Superuser (Admin):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the Development Server:**
   ```bash
   python manage.py runserver
   ```
   The application will be accessible at [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

---

## Project Structure
- `dineboard/` - Main project configuration settings, URLs, and WSGI/ASGI configurations.
- `accounts/` - User authentication, profiles, and JWT handler app.
- `categories/` - Menu categories management app.
- `menu/` - Menu items management app.
- `offers/` - Deals, coupons, and offers management app.
- `dashboard/` - Analytical / admin overview dashboard app.
- `templates/` - HTML templates.
- `static/` - Static assets (CSS, JS, Images).
- `Dockerfile` - Containerization setup.
