# notes/create_note.py
import datetime

def _normalize_title(title: str) -> str:
    """Удаляет лишние пробелы из заголовка."""
    return " ".join(title.strip().split())

def create_note(title: str, author: str, text: str) -> dict:
    """Создаёт новый конспект.

    :param title: заголовок конспекта (не пустой)
    :param author: имя автора (не пустое)
    :param text: текст конспекта
    :return: словарь с полями title, author, created_at, text, coauthors
    :raises ValueError: если title или author пусты
    """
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
