# IPS UI tests

Проверки глюкозы и тревог на [учебном дашборде](https://ips.alexgallax-edu.ru/dashboard). У каждого теста свой ID помпы.

## Запуск тестов

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

## Отчёт Allure

Pytest сохраняет результаты в `allure-results`. Для сборки HTML-отчёта нужны Node.js и Java.

```bash
npx --yes allure-commandline@2.46.2 generate --single-file --lang ru --output allure-report-rebuilt allure-results
```

Открыть `allure-report-rebuilt/index.html` в браузере.
