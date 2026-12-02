# main.py
from notes.create_note import create_note
from storage.json_storage import save_notes

def main():
    print("--- StudyTogether ---")
    try:
        notes_list = [
            create_note("Лекция по Git", "Дмитрий", "Основы ветвления..."),
            # Специально вызовем ошибку (пустой автор), чтобы проверить работу try-except
            # create_note("Ошибка", "", "Текст") 
            create_note("Семинар по Python", "Иванов", "Функции и словари...")
        ]
        
        for note in notes_list:
            print(f"Создан конспект: {note['title']} (Автор: {note['author']})")
            
        save_notes("data/notes.json", notes_list)
        print("Конспекты успешно сохранены!")
        
    except ValueError as e:
        print(f"Ошибка при создании конспекта: {e}")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()
