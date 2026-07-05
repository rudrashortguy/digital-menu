# digital-menu

Digital menu QR code builder

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, qrcode, pillow, pydantic, python-multipart

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t digital-menu .
docker run -p 8000:8000 digital-menu
```
