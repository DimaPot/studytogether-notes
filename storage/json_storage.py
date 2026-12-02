# storage/json_storage.py
import json

def save_notes(filepath: str, notes: list) -> None:
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)

def load_notes(filepath: str) -> list:
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)
