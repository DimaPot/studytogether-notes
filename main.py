# main.py
from notes.create_note import create_note

def main():
    print("--- StudyTogether ---")
    note1 = create_note("Лекция по Git", "Дмитрий", "Основы ветвления...")
    note2 = create_note("Семинар по Python", "Иванов", "Функции и словари...")
    
    print(f"Создан конспект: {note1['title']} (Автор: {note1['author']})")
    print(f"Создан конспект: {note2['title']} (Автор: {note2['author']})")

if __name__ == "__main__":
    main()
