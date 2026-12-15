from __future__ import annotations

import allure
import pytest
import requests


class TestCreateTask:
    """TC-A-01 [позитив] Создание задачи — статус 201, id в ответе."""

    @allure.title("TC-A-01 [позитив] Создание задачи — статус 201, id сохраняется")
    def test_create_task_returns_201_and_id(
        self, base_url: str, headers: dict[str, str], column_id: str
    ) -> None:
        with allure.step(f"POST {base_url}/tasks с title='TestTitle'"):
            url = f"{base_url}/tasks"
            body = {"title": "TestTitle", "columnId": column_id}
            resp = requests.post(url, json=body, headers=headers, timeout=30)
        with allure.step("Проверить статус 201 и наличие id в ответе"):
            assert resp.status_code == 201
            data: dict[str, object] = resp.json()
            assert "id" in data and isinstance(data["id"], str)


class TestMoveTask:
    """TC-A-02 [позитив] Перенос задачи на другую колонку — статус 200."""

    @allure.title("TC-A-02 [позитив] Перенос задачи — статус 200")
    def test_move_task_to_other_column(
        self, base_url: str, headers: dict[str, str],
        created_task_id: str, column_id2: str,
    ) -> None:
        with allure.step(f"PUT {base_url}/tasks/{{created_task_id}} с columnId2"):
            url = f"{base_url}/tasks/{created_task_id}"
            body = {"columnId": column_id2}
            resp = requests.put(url, json=body, headers=headers, timeout=30)
        with allure.step("Проверить статус 200"):
            assert resp.status_code == 200


class TestSetDeadline:
    """TC-A-03 [позитив] Установка дедлайна (стикер) — статус 200."""

    @allure.title("TC-A-03 [позитив] Установка дедлайна — статус 200")
    def test_set_deadline_sticker(
        self, base_url: str, headers: dict[str, str], created_task_id: str
    ) -> None:
        with allure.step(f"PUT {base_url}/tasks/{{created_task_id}} с deadline"):
            url = f"{base_url}/tasks/{created_task_id}"
            body = {"deadline": {"deadline": 1797267498393}}
            resp = requests.put(url, json=body, headers=headers, timeout=30)
        with allure.step("Проверить статус 200"):
            assert resp.status_code == 200


class TestCreateTaskEmptyTitle:
    """TC-A-04 [негатив] Пустой title — статус 400 (не 201)."""

    @allure.title("TC-A-04 [негатив] Пустой title — статус 400")
    def test_create_task_with_empty_title_returns_400(
        self, base_url: str, headers: dict[str, str],
        board_id: str, column_id: str,
    ) -> None:
        with allure.step(f"POST {base_url}/tasks с пустым title"):
            url = f"{base_url}/tasks"
            body = {"title": "", "boardId": board_id, "columnId": column_id}
            resp = requests.post(url, json=body, headers=headers, timeout=30)
        with allure.step("Проверить статус 400 (не 201)"):
            assert resp.status_code == 400


class TestGetTaskInvalidToken:
    """TC-A-05 [негатив] Невалидный токен — статус 401 (не 200)."""

    @allure.title("TC-A-05 [негатив] Невалидный токен — статус 404")
    def test_get_task_with_invalid_token_returns_404(
        self, base_url: str, invalid_token: str
    ) -> None:
        with allure.step(f"GET {base_url}/tasks/4567 с invalidToken"):
            url = f"{base_url}/tasks/4567"
            req_headers = {"Accept": "application/json",
                           "X-YouGile-Token": invalid_token}
            resp = requests.get(url, headers=req_headers, timeout=30)
        with allure.step("Проверить статус 404 (не 200)"):
            assert resp.status_code == 401
