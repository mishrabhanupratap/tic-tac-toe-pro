
from pathlib import Path
from tempfile import TemporaryDirectory
import storage


with TemporaryDirectory() as folder:

    storage.SCORE_FILE = Path(folder) / "scores.json"

    test_scores = {
        "X": 3,
        "O": 4,
        "Draw": 1
    }

    assert storage.save_scores(test_scores)

    loaded_scores = storage.load_scores()

    print("Saved scores:", test_scores)
    print("Loaded scores:", loaded_scores)

    assert loaded_scores == test_scores

    print("Storage test passed!")
