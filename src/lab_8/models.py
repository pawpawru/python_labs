from datetime import date

# Перечень ключей записи, на который полагаются функции
STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")

def make_student(fio, birthdate, group, gpa) -> dict:
    """Собирает запись, проверяя каждое поле."""
    # Валидация ФИО
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("Поле 'fio' должно быть непустой строкой")
    
    # Валидация даты рождения
    if not isinstance(birthdate, str):
        raise ValueError("Поле 'birthdate' должно быть строкой")
    try:
        b_date = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError("Неверный формат даты 'birthdate'. Ожидается YYYY-MM-DD или дата не существует")
    
    if b_date > date.today():
        raise ValueError("Дата рождения 'birthdate' не может быть в будущем")
        
    # Валидация группы
    if not isinstance(group, str) or not group.strip():
        raise ValueError("Поле 'group' должно быть непустой строкой")
        
    # Валидация GPA (не bool, int или float, от 0 до 5)
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("Поле 'gpa' должно быть числом (не bool)")
        
    gpa_float = float(gpa)
    if not (0 <= gpa_float <= 5):
        raise ValueError("Поле 'gpa' должно быть в диапазоне от 0 до 5")
        
    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": gpa_float
    }

def validate_student(rec: dict) -> None:
    """Проверяет готовый словарь: набор ключей и значения."""
    if not isinstance(rec, dict):
        raise ValueError("Запись должна быть словарем")
        
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError(f"Запись содержит неверный набор ключей. Ожидается: {STUDENT_FIELDS}")
        
    # Проверка значений
    make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])

def student_age(rec: dict, today=None) -> int:
    """Возвращает количество полных лет на заданную дату."""
    b_date = date.fromisoformat(rec["birthdate"])
    today_date = today or date.today()
    
    # Вычисляем разницу в годах и вычитаем 1, если день рождения в этом году еще не наступил
    age = today_date.year - b_date.year - ((today_date.month, today_date.day) < (b_date.month, b_date.day))
    return age

def format_student(rec: dict) -> str:
    """Красивый вывод записи в виде строки."""
    fio_parts = rec["fio"].split()
    
    # Форматирование инициалов (из ЛР1)
    if len(fio_parts) >= 3:
        initials = f"{fio_parts[0]} {fio_parts[1][0]}.{fio_parts[2][0]}."
    elif len(fio_parts) == 2:
        initials = f"{fio_parts[0]} {fio_parts[1][0]}."
    else:
        initials = rec["fio"]
        
    age = student_age(rec)
    return f"{initials} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"

def student_to_dict(rec: dict) -> dict:
    """Возвращает копию записи для сериализации."""
    validate_student(rec)
    return rec.copy()

def student_from_dict(d: dict) -> dict:
    """Десериализация: берёт нужные ключи, приводит gpa к float, валидирует."""
    if not isinstance(d, dict):
        raise ValueError("Запись должна быть словарём")

    missing = set(STUDENT_FIELDS) - set(d)
    extra = set(d) - set(STUDENT_FIELDS)

    if missing:
        raise ValueError(f"Отсутствуют обязательные ключи: {sorted(missing)}")
    if extra:
        raise ValueError(f"Лишние ключи в записи: {sorted(extra)}")

    raw_gpa = d["gpa"]
    if isinstance(raw_gpa, bool):
        raise TypeError("Поле 'gpa' должно быть числом (не bool)")

    try:
        gpa = float(raw_gpa)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"Некорректное значение gpa: {raw_gpa!r}") from exc

    return make_student(d["fio"], d["birthdate"], d["group"], gpa)