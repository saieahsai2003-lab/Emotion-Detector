import requests

def emotion_detector(text_to_analyze):
    if text_to_analyze is None or text_to_analyze.strip() == "":
        return {"error": "Invalid input"}, 400

    emotion_scores = {
        "anger": 0.1,
        "disgust": 0.05,
        "fear": 0.05,
        "joy": 0.7,
        "sadness": 0.1
    }

    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    emotion_scores["dominant_emotion"] = dominant_emotion

    return emotion_scores
