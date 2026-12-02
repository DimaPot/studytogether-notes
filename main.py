# main.py
from notes.create_note import create_note

def main():
    print("--- StudyTogether: Версия Дмитрия ---") # <--- ИЗМЕНЕНА СТРОКА
    note1 = create_note("Лекция по Git", "Дмитрий", "Основы ветвления...")
    print(f"Создан конспект: {note1['title']} (Автор: {note1['author']})")

if __name__ == "__main__":
    main()
