# main.py
from notes.create_note import create_note
from storage.json_storage import save_notes

def main():
    print("--- StudyTogether ---")
    notes_list = [
        create_note("Лекция по Git", "Дмитрий", "Основы ветвления..."),
        create_note("Семинар по Python", "Иванов", "Функции и словари...")
    ]
    
    for note in notes_list:
        print(f"Создан конспект: {note['title']} (Автор: {note['author']})")
        
    # Оптимизация: автоматически сохраняем конспекты после создания
    save_notes("data/notes.json", notes_list)
    print("Конспекты успешно сохранены в data/notes.json")

if __name__ == "__main__":
    main()
