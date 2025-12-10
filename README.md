    # Predictive Procurement - Full Stack Demo

This repo is a demo full-stack Predictive Procurement system (Django REST backend + React frontend).

Run locally (without Docker):

1. Backend
```
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_data.json
python manage.py runserver
```

2. Frontend
```
cd frontend
npm install
npm start
```

Or run with Docker Compose:
```
docker-compose up --build
```

API base: http://localhost:8000/api/

Endpoints include `/forecast/`, `/supplier_recommend/`, `/negotiation_sim/`, `/suppliers/`, `/orders/`.

The `backend/ds_models/trainer.py` script trains Prophet models per category and saves them to `ds_models/models`.
