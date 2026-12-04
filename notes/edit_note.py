def edit_note(note: dict, new_text: str) -> dict:
    updated_note = note.copy()
    updated_note["text"] = new_text
    return updated_note
