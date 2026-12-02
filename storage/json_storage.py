# storage/json_storage.py
import json
import os

def save_notes(filepath: str, notes: list) -> None:
    """Сохраняет список конспектов в файл JSON.
    
    :param filepath: путь к файлу
    :param notes: список словарей с конспектами
    :raises RuntimeError: при ошибке записи файла
    """
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(notes, f, ensure_ascii=False, indent=4)
    except OSError as e:
        raise RuntimeError(f"Ошибка при сохранении файла: {e}")

def load_notes(filepath: str) -> list:
    """Загружает список конспектов из файла JSON.
    
    :param filepath: путь к файлу
    :return: список конспектов (пустой список, если файла нет)
    :raises ValueError: если файл содержит некорректный JSON
    """
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise ValueError("Файл поврежден или не является корректным JSON")
