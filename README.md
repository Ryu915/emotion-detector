# Emotion Detector

## Project Name
**Emotion Detector** — Final Project for the *Developing AI Applications with Python and Flask* course (IBM Skills Network).

## Description
This project is a web application that detects emotions (anger, disgust, fear, joy, and sadness) expressed in a piece of text, and identifies the dominant emotion. It uses the **Watson NLP** library for emotion analysis and is deployed as a web app using **Flask**.

## Author
Your Name Here

## Project Structure
```
emotion_detector/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── static/
│   └── mywebscript.js
├── server.py
├── test_emotion_detection.py
├── requirements.txt
└── README.md
```

## Features
- Detects anger, disgust, fear, joy, and sadness scores for a given text using Watson NLP.
- Identifies and returns the dominant emotion.
- Formats output into a clear, human-readable response.
- Packaged as an installable Python module (`EmotionDetection`).
- Includes unit tests covering all five emotion categories.
- Deployed as a Flask web application with a simple HTML/JS front end.
- Includes error handling for blank/invalid input (returns HTTP 400).
- Passes static code analysis via `pylint`.

## How to Run
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the Flask server:
   ```
   python server.py
   ```
3. Open the app in a browser at `http://localhost:5000`.

## How to Test
```
python -m unittest test_emotion_detection.py
```

## How to Run Static Code Analysis
```
pylint server.py
```
