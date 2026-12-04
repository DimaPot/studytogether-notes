def edit_note(note: dict, new_text: str) -> dict:
    if not isinstance(note, dict):
        raise TypeError("Конспект должен быть словарем")
    updated_note = note.copy()
    updated_note["text"] = new_text
    return updated_note
