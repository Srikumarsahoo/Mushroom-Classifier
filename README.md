# Mushroom Classifier

A FastAPI web application that predicts whether a mushroom is likely **Edible** or **Poisonous** from simple visual traits such as odor, bruising, gill color, spore print color, cap color, and habitat.

The app includes a guided HTML/CSS frontend, a `/predict` API endpoint, pytest tests, and a Vercel deployment configuration.

> Important: This project is for learning, testing, and demonstration only. Never eat wild mushrooms based only on an app prediction.

## Features

- FastAPI backend with automatic API docs
- Guided frontend form for non-technical users
- Input validation with Pydantic
- Prediction endpoint with confidence score
- Static CSS and custom hero image
- Health check endpoint for deployment checks
- Pytest test suite
- Vercel configuration included

## Project Structure

```text
.
├── frontend/
│   ├── app.py
│   └── templates/
│       └── index.html
├── model/
│   ├── mushroom_classifier.pkl
│   └── predict.py
├── schema/
│   ├── predict_response.py
│   └── user_input.py
├── static/
│   ├── mushroom-hero.png
│   └── style.css
├── tests/
│   └── test_app.py
├── main.py
├── pytest.ini
├── requirements.txt
└── vercel.json
```

## Requirements

- Python 3.11 or newer
- pip

## Local Setup

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```bash
venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

API docs:

```text
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
pytest
```

Expected result:

```text
4 passed
```

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

### Predict Mushroom Safety

```http
POST /predict
```

Example request:

```json
{
  "odor": "f",
  "bruises": "f",
  "gill_color": "b",
  "spore_print_color": "w",
  "cap_color": "n",
  "habitat": "p"
}
```

Example response:

```json
{
  "prediction": "Poisonous",
  "confidence": 92.0
}
```

## Model Notes

The app expects `model/mushroom_classifier.pkl` to contain a trained model object with:

- `predict(...)`
- `predict_proba(...)`

If the file is missing or does not contain a valid predictor, the app falls back to a simple rule-based classifier so the API and frontend still run. For real ML deployment, replace the `.pkl` file with your trained pipeline/model.

## Deploy To Vercel

This repository includes `vercel.json`, configured to serve the FastAPI app from `main.py`.

1. Push this project to GitHub.
2. Import the repository in Vercel.
3. Keep the default build settings.
4. Deploy.

You can also deploy with the Vercel CLI:

```bash
npm install -g vercel
vercel login
vercel
vercel --prod
```

After deployment, verify:

```text
https://your-project.vercel.app/health
```

## GitHub Push

```bash
git init
git add .
git commit -m "Initial mushroom classifier app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

## Safety Disclaimer

Mushroom identification can be dangerous. Similar-looking mushrooms can have very different toxicity. This application should not be used as a real-world safety tool or as the only source for mushroom identification.
