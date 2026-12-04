def edit_note(note: dict, new_text: str) -> dict:
    note["text"] = new_text
    return note
