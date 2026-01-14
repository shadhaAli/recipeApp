=== SMART RECIPE ORGANIZER — DEMO INSTRUCTIONS ===

1. Extract this ZIP.
2. Open terminal in 'source_code' folder.
3. Run:
      python -m venv venv
      venv\Scripts\activate          (Windows)
      pip install -r requirements.txt
      python manage.py migrate
      python manage.py createsuperuser  → use: admin / admin123
      python manage.py runserver

4. Open browser: http://127.0.0.1:8000/home/

Features demonstrated:
- Home page with pantry & recipe suggestions
- Recipe list, detail, and add/edit forms
- Admin panel for data management

All code is pure Django + SQLite — no external dependencies.