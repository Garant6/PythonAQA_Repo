## Allure-отчёт
1. Установить Allure CLI (отдельно от requirements.txt):
   - macOS:  brew install allure
   - Linux:  sudo apt install allure  (или скачать с github.com/allure-framework/allure2)
   - Windows: choco install allure (или zip с releases)
2. Прогон с записью результатов:
   pytest --alluredir=allure-results
3. Генерация отчёта (в папке allure-results уже лежат .json после прогона):
   allure generate allure-results --clean -o allure-report
4. Открыть:  allure open allure-report
   (или открыть allure-report/index.html в браузере — для сдачи приложите скриншоты)