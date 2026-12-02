# notes/create_note.py
import datetime

def create_note(title: str, author: str, text: str) -> dict:
    return {
        "title": title,
        "author": author,
        "created_at": datetime.datetime.now().isoformat(),
        "text": text,
        "coauthors": [],
    }
