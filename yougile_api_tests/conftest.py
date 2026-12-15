from pathlib import Path
import allure
import pytest
import requests
from config.config import CONFIG


def _find_project_root() -> Path:

    here = Path(__file__).resolve()
    root = here
    while root.parent != root and not (root / "pytest.ini").exists():
        root = root.parent
    if root.parent == root:
        raise FileNotFoundError(
        )
    return root


def _load_config() -> dict[str, str]:
    """Вернуть CONFIG из config/config.py, проверив, что файл существует."""
    root = _find_project_root()
    config_path = root / "config" / "config.py"
    if not config_path.exists():
        raise FileNotFoundError(
            f"config/config.py не найден: {config_path}. "
            "Скопируйте config/config.py.example в config/config.py "
            "и заполните token."
        )
    return CONFIG


@pytest.fixture(scope="session", autouse=True)
def allure_environment(config: dict[str, str]) -> None:
    """Окружение в Allure-отчёт (base_url, board_id)."""
    allure.dynamic.description(
        f"API: {config['base_url']}; board: {config.get('board_id', 'не задан')}"
    )


@pytest.fixture(scope="session")
def config() -> dict[str, str]:
    """Конфигурация: base_url, токен, id доски/колонок (из config/config.py)."""
    return _load_config()


@pytest.fixture(scope="session")
def token(config: dict[str, str]) -> str:
    """Готовый Token из config, без логина в тестах."""
    tok: str = config["token"]
    if not tok or tok.startswith("вставьте") or len(tok) < 20:
        raise ValueError(
        )
    return tok


@pytest.fixture(scope="session")
def headers(token: str) -> dict[str, str]:
    """Заголовки взяты как в коллекции Postman: JSON + Token."""
    return {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
    }


@pytest.fixture(scope="session")
def base_url(config: dict[str, str]) -> str:
    """Базовый URL API из коллекции: https://ru.yougile.com/api-v2."""
    return config["base_url"].rstrip("/")


@pytest.fixture(scope="session")
def board_id(config: dict[str, str]) -> str:
    """ID доски для TC-A-04 (пустой title)."""
    return config["board_id"]


@pytest.fixture(scope="session")
def column_id(config: dict[str, str]) -> str:
    """ID колонки «К выполнению» — тело POST /tasks."""
    return config["column_id"]


@pytest.fixture(scope="session")
def column_id2(config: dict[str, str]) -> str:
    """ID колонки «В работе» — для переноса (TC-A-02)."""
    return config["column_id2"]


@pytest.fixture(scope="session")
def invalid_token(config: dict[str, str]) -> str:
    """Невалидный токен для TC-A-05 (из config/config.py, не из коллекции)."""
    return config["invalid_token"]


@pytest.fixture
def created_task_id(base_url: str, headers: dict[str, str],
                    column_id: str) -> str:
    """
    Создаёт временную задачу, отдаёт её id, после теста удаляет.
    """
    url = f"{base_url}/tasks"
    body = {"title": "autotest-temp", "columnId": column_id}
    resp = requests.post(url, json=body, headers=headers, timeout=30)
    resp.raise_for_status()
    task_id: str = resp.json()["id"]
    yield task_id
    requests.delete(f"{base_url}/tasks/{task_id}", headers=headers, timeout=30)
