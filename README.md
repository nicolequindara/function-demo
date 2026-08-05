# function-demo

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

API available at http://127.0.0.1:8000, interactive docs at http://127.0.0.1:8000/docs.
