# Emotion Detection Application

A Python and Flask application that sends text to the IBM Watson NLP
EmotionPredict service and displays five emotion scores plus the dominant
emotion.

## Requirements

- Python 3.9 or newer
- Internet access to the IBM Skills Network Watson NLP endpoint
- Flask, requests, and pylint

## Setup in VS Code (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run unit tests

```powershell
python -m unittest -v
```

The unit tests mock the remote service, so they do not require network access.

## Run the web application

```powershell
python server.py
```

Open http://127.0.0.1:5000 in a browser.

## Static analysis

```powershell
pylint server.py emotion_detection.py
```

Pylint's score depends on the installed Pylint version and configuration.
Review any reported messages rather than assuming a perfect score.

## GitHub

Create a public repository named `emotion-detection-project`, then from
the project folder run:

```powershell
git init
git add .
git commit -m "Create emotion detection application"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/emotion-detection-project.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Watson service note

The application uses the IBM Skills Network endpoint configured in
`emotion_detection.py`. The endpoint may only be reachable in the
associated IBM Skills Network lab environment. A network or service
availability error is not proof that the Python code failed to import.
