# Death Star Builder (Intentionally Buggy)
Run locally:
```bash
python -m venv venv && . venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata initial || true  # ignore if none
python manage.py seed  # load sample data (includes XSS/RCE demonstration)
python manage.py runserver
```
Open http://127.0.0.1:8000/ and explore UI. API at /api/...
Security issues are intentional for interview purposes.
