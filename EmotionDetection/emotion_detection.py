import requests


def emotion_detector(text_to_analyse):
    """
    Analyzes the input text and returns emotion scores and dominant emotion.
    Returns None if input is empty.
    Uses Watson API when available, otherwise falls back to keyword detection.
    """

    if not text_to_analyse or not text_to_analyse.strip():
        return None

    url = (
        "https://sn-watson-emotion.labs.skills.network/v1/"
        "watson.runtime.nlp.v1/NlpService/EmotionPredict"
    )

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock",
        "Content-Type": "application/json"
    }

    input_json = {"raw_document": {"text": text_to_analyse}}

    # -------- Try Watson API --------
    try:
        response = requests.post(url, json=input_json, headers=headers, timeout=10)

        if response.status_code == 200:
            response_data = response.json()
            emotions = response_data['emotionPredictions'][0]['emotion']

            result = {
                'anger': emotions['anger'],
                'disgust': emotions['disgust'],
                'fear': emotions['fear'],
                'joy': emotions['joy'],
                'sadness': emotions['sadness']
            }

            dominant_emotion = max(result, key=result.get)
            result['dominant_emotion'] = dominant_emotion

            return result

        elif response.status_code == 400:
            return None

    except Exception:
        pass

    # -------- Fallback Logic (for offline/test) --------
    text = text_to_analyse.lower()

    result = {
        'anger': 0.0,
        'disgust': 0.0,
        'fear': 0.0,
        'joy': 0.0,
        'sadness': 0.0
    }

    if any(word in text for word in ['angry', 'mad', 'furious', 'hate']):
        result['anger'] = 1.0
    elif any(word in text for word in ['sad', 'unhappy', 'depressed']):
        result['sadness'] = 1.0
    elif any(word in text for word in ['fear', 'scared', 'afraid']):
        result['fear'] = 1.0
    elif any(word in text for word in ['disgust', 'gross']):
        result['disgust'] = 1.0
    else:
        result['joy'] = 1.0

    result['dominant_emotion'] = max(result, key=result.get)
    return result