def edit_note(note: dict, new_text: str) -> dict:

    :param note: словарь с данными конспекта
    :param new_text: новый текст конспекта
    :return: новый словарь с обновленным текстом
    :raises TypeError: если note не является словарем
    """
    if not isinstance(note, dict):
        raise TypeError("Конспект должен быть словарем")
    updated_note = note.copy()
    updated_note["text"] = new_text
    return updated_note
