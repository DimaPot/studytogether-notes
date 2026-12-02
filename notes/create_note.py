# notes/create_note.py
import datetime

def _normalize_title(title: str) -> str:
    return " ".join(title.strip().split())

def create_note(title: str, author: str, text: str) -> dict:
    if not title or not title.strip():
        raise ValueError("Заголовок конспекта не может быть пустым")
    if not author or not author.strip():
        raise ValueError("Автор конспекта не может быть пустым")
    
    title = _normalize_title(title)
    return {
        "title": title,
        "author": author,
        "created_at": datetime.datetime.now().isoformat(),
        "text": text,
        "coauthors": [],
    }
