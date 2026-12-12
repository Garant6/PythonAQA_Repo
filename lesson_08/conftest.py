import pytest
from faker import Faker
from PageObject import ProjectApi


BASE_URL = "https://yougile.com"

#В TOKEN вставить токен, который я вписал рядом с ссылкой на пулл реквест
#После проверки ДЗ я удалю токен
TOKEN = "R+JtrWG2e68RLnYIfF701J-E3a0PCtKLZi1siNc-+ZXUzakwaVGZ68X0mO66NP6C"

fake = Faker()

@pytest.fixture(scope="session")
def api_client():
    if TOKEN == "YOUR_API_KEY_HERE":
        pytest.fail("Необходимо установить переменную окружения YOUGILE_API_KEY")
    return ProjectApi(BASE_URL, TOKEN)

@pytest.fixture(scope="function")
def created_project(api_client):
    """Фикстура создает проект с уникальным названием для тестов и возвращает его ID."""
    unique_title = fake.company()
    payload = {"title": unique_title}
    
    response = api_client.create_project(payload)
    assert response.status_code == 201, f"Не удалось создать проект: {response.text}"
    
    project_data = response.json()
    project_id = project_data.get("id")
    assert project_id is not None, "В ответе отсутствует id проекта"
    
    yield project_id

# По идее ещё нужно бы его потом удалить, но т.к. в обязательных требованиях нет этого - не вписал.
