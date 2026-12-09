# IPS UI tests

Проверки глюкозы и тревог на [учебном дашборде](https://ips.alexgallax-edu.ru/dashboard). У каждого теста свой ID помпы.

## GitHub Actions

Тесты запускаются при push в `feature/ui-tests`. Отчёт можно скачать в разделе [Actions](https://github.com/iaroslavreel-cyber/Avtomatization-5-sem_task-3/actions): открыть последний запуск UI tests, скачать `allure-report` из Artifacts, распаковать архив и открыть `index.html`.

## Запуск тестов

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

## Отчёт Allure

Pytest сохраняет результаты в `allure-results`. Для локальной сборки HTML нужны Node.js и Java.

```bash
npx --yes allure-commandline@2.46.2 generate --single-file --lang ru --output allure-report-rebuilt allure-results
```

Открыть `allure-report-rebuilt/index.html` в браузере.
