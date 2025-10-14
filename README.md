## Дипломный проект 2 часть
<hr>

## Студент: Агата Ничипорчик

## <h>Когорта: #28</h>
<hr>

## <h>Project: Stellar Burgers</h>

## <h>Инструкция по запуску:</h>

### <h>1. Установите зависимости:</h>

> pip install -r requirements.txt</h>

### <h>2. Запустить все тесты и записать отчет:</h>

> pytest --alluredir=./allure-results

### <h>3. Посмотреть отчет по прогону html</h>

> allure serve ./allure-results


<hr>

<h3 align="left" style="color:green">Project files and description:</h3>

| Название файла       | Содержание файла                      |
|----------------------|---------------------------------------|
| Tests dir            | Директория с тестами                  |
| conftest.py          | Фикстуры                              |
| test_create_order.py | Проверка создания нового заказа       |
| test_create_user.py  | Проверка создания нового пользователя |
| test_login.py        | Проверка логирования пользователя     |
|----------------------|---------------------------------------|
| data.py                | Данные для входа, регистрации     |
| generators.py          | Генерация тестовых данных         |
| urls.py                | Url и API ручки                   |
| requirements.txt       | Файл с зависимостями              |
| allure_results.dir     | Папка с отчетами Allure           |
| README.md              | Документация                      |
