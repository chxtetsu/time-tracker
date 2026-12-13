# Учёт времени по задачам

Небольшой трекер времени на стандартной библиотеке Python. Устанавливать
зависимости не нужно.

## Запуск

Откройте терминал в папке проекта. В Windows запустите команды через `py`:

```powershell
py tracker.py start "Математика"
py tracker.py stop
py tracker.py report
```

На macOS или Linux используйте `python3` вместо `py`:

```sh
python3 tracker.py start "Математика"
python3 tracker.py stop
python3 tracker.py report
```

`start` начинает отсчёт указанной задачи. Пока задача запущена, файл
`state.json` хранит её название и время начала. `stop` завершает отсчёт,
добавляет запись в `log.csv` и удаляет `state.json`. Если активной задачи нет,
`stop` сообщает об этом; повторный `start` не перезаписывает текущую задачу.

`report` показывает сумму целых минут по каждой задаче за текущую местную дату.
Журнал `log.csv` хранит дату, задачу, время начала и окончания, а также минуты.

## Проверки

В Windows:

```powershell
py test_tracker.py
```

На macOS или Linux:

```sh
python3 test_tracker.py
```
