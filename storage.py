
import json
from pathlib import Path


SCORE_FILE = Path(__file__).resolve().parent / "scores.json"


def load_scores():

    default_scores = {
        "X": 0,
        "O": 0,
        "Draw": 0
    }

    try:
        with open(SCORE_FILE, "r", encoding="utf-8") as file:
            scores = json.load(file)

        if not isinstance(scores, dict):
            return default_scores

        for key in default_scores:
            value = scores.get(key)

            if type(value) is int and value >= 0:
                default_scores[key] = value

        return default_scores

    except (OSError, ValueError):
        return default_scores


def save_scores(scores):

    try:
        with open(SCORE_FILE, "w", encoding="utf-8") as file:
            json.dump(scores, file, indent=4)

        return True

    except OSError:
        return False
