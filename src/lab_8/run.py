from lab_8.models import (
    STUDENT_FIELDS,
    make_student,
    validate_student,
    student_age,
    format_student,
    student_to_dict,
    student_from_dict,
)
from lab_8.serialize import students_to_json, students_from_json


INPUT = "../data/lab_8/students_input.json"
OUTPUT = "../data/lab_8/students_output.json"
BAD = "../data/lab_8/students_bad.json"


def main() -> None:
    # 1. Корректный вход: from_json -> список записей
    students = students_from_json(INPUT)
    print(f"[input] loaded {len(students)} students from {INPUT}")

    # 2. Демонстрация функций над записью
    s = students[0]
    print("\n[record] first student:")
    print(f"  dict         : {s}")
    print(f"  fields       : {tuple(s)}")
    print(f"  format       : {format_student(s)}")
    print(f"  age          : {student_age(s)}")

    # копия не должна быть тем же объектом
    copy = student_to_dict(s)
    print(f"  copy is same : {copy is s}")  # ожидается False

    # 3. Сериализация обратно (создаст/перезапишет students_output.json)
    students_to_json(students, OUTPUT)
    print(f"\n[output] written {len(students)} students to {OUTPUT}")

    # 4. Битый файл: сработает политика из serialize.py
    print(f"\n[bad] reading {BAD} ...")
    try:
        bad = students_from_json(BAD)
    except ValueError as e:
        print(f"[bad] strict-policy raised ValueError:")
        print(f"      {e}")
    else:
        print(f"[bad] skip-policy: loaded {len(bad)} good records, "
              f"skipped {_count(BAD) - len(bad)}")

    # 5. Точечные проверки валидации (чтобы было что на скриншот)
    print("\n[check] make_student with bad date:")
    try:
        make_student("Тестов Тест Тестович", "2003-02-30", "БИВТ-26-6-1", 4.0)
    except ValueError as e:
        print(f"  ValueError: {e}")

    print("\n[check] make_student with gpa = 7:")
    try:
        make_student("Тестов Тест Тестович", "2007-05-14", "БИВТ-26-6-1", 7)
    except ValueError as e:
        print(f"  ValueError: {e}")

    print("\n[check] student_from_dict with extra key:")
    try:
        student_from_dict({
            "fio": "Тестов Тест Тестович",
            "birthdate": "2007-05-14",
            "group": "БИВТ-26-6-1",
            "gpa": 4.0,
            "email": "x@example.com",
        })
    except ValueError as e:
        print(f"  ValueError: {e}")


def _count(path: str) -> int:
    """Сколько записей в JSON-массиве (без валидации)."""
    import json
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return len(data) if isinstance(data, list) else 0


if __name__ == "__main__":
    main()