## Лабораторная работа № 9
## Команды запуска

```bash
cd src
py -m lab_9.cli_students add --db ../data/lab9/samples/students.csv --fio "Иванов Иван Иванович" --birthdate "2007-10-10" --group "БИВТ-26-6-5" --gpa 4.6
py -m lab_9.cli_students add --db ../data/lab9/samples/students.csv --fio "Смирнова Анна Сергеевна" --birthdate "2008-03-22" --group "БИВТ-26-6-5" --gpa 4.9
py -m lab_9.cli_students list --db ../data/lab9/samples/students.csv --sort gpa
py -m lab_9.cli_students find --db ../data/lab9/samples/students.csv --q "смирнова"
py -m lab_9.cli_students update --db ../data/lab9/samples/students.csv --fio "Иванов Иван Иванович" --gpa 4.8 --group "БИВТ-26-6-2"
py -m lab_9.cli_students add --db ../data/lab9/samples/students.csv --fio "Петров Пётр Петрович" --birthdate "2007-05-01" --group "БИВТ-26-6-5" --gpa 5.5
```

![терминал](../../images/lab_9/img_01.png)

## Описание функций

### Модуль `cli_students.py`

* `add_db_argument(parser)` — добавляет подкоманде общий параметр `--db` (путь к CSV, по умолчанию `DEFAULT_DB`).
* `build_parser()` — создаёт парсер `argparse` и настраивает подкоманды `add`, `list`, `find`, `remove`, `update`.
* `run_command(parser, args)` — запускает логику выбранной подкоманды и выводит результат или ошибку.
* `main()` — точка входа CLI: парсит аргументы, вызывает `run_command` и перехватывает `ValueError` / `TypeError` с кодом выхода `1`.

### Модуль `group.py`

* `save_students(path, students)` — валидирует записи и перезаписывает CSV заголовком и строками студентов.
* `ensure_storage(path)` — создаёт каталоги и пустой CSV-файл с заголовком, если его ещё нет.
* `load_students(path)` — читает CSV через `csv.DictReader`, проверяет заголовок и колонки, преобразует строки в словари студентов через `student_from_dict`.
* `add_student(path, student)` — валидирует запись, дописывает в список студентов и сохраняет файл.
* `list_students(path, sort_by=None)` — возвращает всех студентов без сортировки или по `fio` / `gpa`.
* `find_students(path, substr)` — возвращает студентов, у которых `substr` входит в `fio` (без учёта регистра).
* `remove_student(path, fio)` — удаляет все записи с точным совпадением `fio` и возвращает их количество.
* `update_student(path, fio, **fields)` — обновляет указанные поля первой записи с нужным `fio`, валидирует результат и возвращает `True` или `False`.

### Итоговое состояние `students.csv`

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-10-10,БИВТ-26-6-2,4.8
Смирнова Анна Сергеевна,2008-03-22,БИВТ-26-6-5,4.9
```