"""Persist the longest rally between sessions."""
from config import RECORD_FILE


def load_record():
    try:
        return max(0, int(RECORD_FILE.read_text().strip()))
    except (OSError, ValueError):
        return 0


def save_record(best_rally):
    try:
        RECORD_FILE.parent.mkdir(parents=True, exist_ok=True)
        RECORD_FILE.write_text(str(best_rally))
    except OSError as error:
        print('Could not save rally record:', error)
