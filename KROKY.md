# Лаба «CI з GitHub Actions» — по шагам

`flask-ci-demo/` — репозиторий (всё как в методичке). `dlya_krokiv/` — заготовки для шагов 4–5, в репо НЕ кладём.

## 1. Репозиторий
На GitHub: New repository → имя `flask-ci-demo` → Public → без README → Create.
В папке `flask-ci-demo`:

    git init -b main
    git add .
    git commit -m "Flask CI demo"
    git remote add origin https://github.com/Saaaabhf/flask-ci-demo.git
    git push -u origin main

## 2. Зелёный запуск
Вкладка **Actions** → оба job зелёные, в Summary таблица покрытия (100%). Скопируй ссылку на запуск.

## 3. Образ
На главной репо справа **Packages → flask-ci-demo**. Если приватный: Package settings → Change visibility → Public.

    docker pull ghcr.io/saaaabhf/flask-ci-demo:latest
    docker run --rm -p 8000:8000 ghcr.io/saaaabhf/flask-ci-demo:latest
    curl http://localhost:8000/health

## 4. Красный из-за покрытия
    git checkout -b feature/stats
Вставь в конец `app/routes.py` код из `dlya_krokiv/stats_route.py`, потом:

    git commit -am "Add /api/stats"
    git push -u origin feature/stats
На GitHub: Compare & pull request → Create pull request.
Будет: тесты зелёные, Check coverage красный (~70%), docker — skipped. Скопируй ссылку.

## 5. Исправление
Скопируй `dlya_krokiv/test_stats.py` в папку `tests/`:

    git add tests/test_stats.py
    git commit -m "Add tests for /api/stats"
    git push
PR станет зелёным.

## 6. Красный из-за теста
В `tests/test_routes.py` в `test_divide_ok` поменяй `2.5` на `3.0`:

    git commit -am "Break test"
    git push
Падает Run unit tests. Скопируй ссылку. Верни `2.5`:

    git commit -am "Fix test"
    git push
На GitHub в PR нажми **Merge pull request**.

## 7. Релиз
    git checkout main
    git pull
    git tag v1.0.0
    git push origin v1.0.0
В Packages появится тег `1.0.0`.

## 8. Защита ветки
Settings → Rules → Rulesets → New branch ruleset → Target: `main` → включить **Require status checks to pass** → добавить `Tests & coverage` → Create.

## Сдача
Впиши три ссылки в README.md (commit + push), сдай ссылку на репозиторий и на пакет.
