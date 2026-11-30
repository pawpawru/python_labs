import json
from lab_8.models import student_to_dict, student_from_dict

def students_to_json(students: list[dict], path: str) -> None:
    """
    Сохраняет список записей в JSON как массив объектов.
    """
    # Готовим данные, создавая копии (и валидируя перед сохранением)
    data = [student_to_dict(s) for s in students]
    
    with open(path, 'w', encoding='utf-8') as f:
        # Сериализуем и записываем напрямую в файл
        f.write(json.dumps(data, ensure_ascii=False, indent=2))

def students_from_json(path: str) -> list[dict]:
    """
    Читает JSON-массив и прогоняет каждую запись через валидацию.
    Используется политика 'skip' для битых записей.
    """
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    if not isinstance(data, list):
        raise ValueError("JSON файл должен содержать массив объектов")
        
    valid_students = []
    skipped_count = 0
    skipped_reasons = []
    
    for i, item in enumerate(data):
        try:
            # Преобразуем словарь в запись студента с валидацией
            student = student_from_dict(item)
            valid_students.append(student)
        except ValueError as e:
            skipped_count += 1
            skipped_reasons.append(f"Запись #{i + 1}: {e}")
            
    # Вывод отчета по политике skip
    if skipped_count > 0:
        print(f"Внимание: пропущено битых записей - {skipped_count}")
        for reason in skipped_reasons:
            print(f" - {reason}")
            
    return valid_students