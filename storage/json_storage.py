# storage/json_storage.py
import json
import os

def save_notes(filepath: str, notes: list) -> None:
    # Оптимизация: создаем директорию, если ее нет
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)

def load_notes(filepath: str) -> list:
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)
