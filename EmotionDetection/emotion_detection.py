"""
This module defines the emotion_detector function, which sends text to the
Watson NLP EmotionPredict service and returns the emotion scores along with
the dominant emotion.
"""

import json
import requests


def emotion_detector(text_to_analyze):
    """
    Sends the given text to the Watson NLP EmotionPredict service and
    returns a dictionary containing the scores for anger, disgust, fear,
    joy, and sadness, as well as the dominant emotion.

    If the input text is blank/invalid (the service returns a 400 status
    code), a dictionary with all values set to None is returned instead.

    Args:
        text_to_analyze (str): The text to run emotion detection on.

    Returns:
        dict: A dictionary with keys 'anger', 'disgust', 'fear', 'joy',
              'sadness', and 'dominant_emotion'.
    """
    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )
    myobj = {"raw_document": {"text": text_to_analyze}}
    header = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    response = requests.post(url, json=myobj, headers=header, timeout=10)

    # Task 7, Activity 1: handle blank/invalid input -> status code 400
    if response.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None,
        }

    formatted_response = json.loads(response.text)
    emotions = formatted_response["emotionPredictions"][0]["emotion"]

    anger = emotions["anger"]
    disgust = emotions["disgust"]
    fear = emotions["fear"]
    joy = emotions["joy"]
    sadness = emotions["sadness"]

    emotion_scores = {
        "anger": anger,
        "disgust": disgust,
        "fear": fear,
        "joy": joy,
        "sadness": sadness,
    }

    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return {
        "anger": anger,
        "disgust": disgust,
        "fear": fear,
        "joy": joy,
        "sadness": sadness,
        "dominant_emotion": dominant_emotion,
    }
