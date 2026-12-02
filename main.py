# main.py
"""
Главный модуль приложения StudyTogether.
Запускает базовый сценарий работы с конспектами.
"""
from notes.create_note import create_note
from storage.json_storage import save_notes

def main():
    """Точка входа в приложение."""
    print("--- StudyTogether ---")
    try:
        # Создаем список конспектов
        notes_list = [
            create_note("Лекция по Git", "Дмитрий", "Основы ветвления..."),
            create_note("Семинар по Python", "Иванов", "Функции и словари...")
        ]
        
        # Выводим информацию о каждом
        for note in notes_list:
            print(f"Создан конспект: {note['title']} (Автор: {note['author']})")
            
        # Сохраняем в файл
        save_notes("data/notes.json", notes_list)
        print("Конспекты успешно сохранены в data/notes.json!")
        
    except ValueError as e:
        print(f"Ошибка валидации данных: {e}")
    except Exception as e:
        print(f"Непредвиденная ошибка: {e}")

if __name__ == "__main__":
    # Запуск программы
    main()
