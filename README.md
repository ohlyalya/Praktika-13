# WEBTEST — Практическая работа 13

API-тестирование JSONPlaceholder с помощью requests, pytest и GitHub Actions.

## Запуск в VS Code (Windows, PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests/ -v -s
```

## Задания 1–4

Тесты уже собраны в итоговом файле `tests/test_api.py`. Для отдельных этапов:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_api.py::test_get_status tests/test_api.py::test_get_content -v -s
.\.venv\Scripts\python.exe -m pytest tests/test_api.py -k "not test_post_by_id" -v -s
Remove-Item Env:API_BASE_URL -ErrorAction SilentlyContinue
.\.venv\Scripts\python.exe -m pytest tests/test_api.py -k "not test_post_by_id" -v -s
$env:API_BASE_URL = "https://jsonplaceholder.typicode.com"
.\.venv\Scripts\python.exe -m pytest tests/test_api.py -k "not test_post_by_id" -v -s
.\.venv\Scripts\python.exe -m pytest tests/ -v -s
```

## Задания 5–6

Создать пустой репозиторий GitHub и отправить проект. Файл `.github/workflows/api-tests.yml` запускается на push и pull_request.
После успешного запуска изменить в `test_get_status` ожидаемый код 200 на 500, сделать commit и push, открыть лог ошибки. Затем восстановить 200, сделать commit и push и проверить новый запуск. В итоговом проекте ожидаемый код равен 200.

Для запросов необходим доступ к https://jsonplaceholder.typicode.com.
