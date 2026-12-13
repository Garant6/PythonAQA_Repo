from faker import Faker


fake = Faker()

class TestProjects:

    # ==================== POST /api-v2/projects ====================
    def test_create_project_positive(self, api_client):
        """Позитивный тест: создание проекта с валидным названием."""
        unique_title = fake.company()
        payload = {'title': unique_title}
        
        response = api_client.create_project(payload)
        
        assert response.status_code == 201
        data = response.json()
        assert "id" in data

    def test_create_project_negative(self, api_client):
        """Негативный тест: создание проекта без обязательного поля title."""
        payload = {}
        
        response = api_client.create_project(payload)
        

        assert response.status_code in (400, 422)

    # ==================== PUT /api-v2/projects/{id} ====================
    def test_update_project_positive(self, api_client, created_project):
        """Позитивный тест: обновление названия существующего проекта."""
        project_id = created_project
        new_title = fake.company()
        payload = {"title": new_title}
        
        response = api_client.update_project(project_id, payload)
        
        assert response.status_code == 200

        get_response = api_client.get_project(project_id)
        assert get_response.status_code == 200
        assert get_response.json().get("title") == new_title

    def test_update_project_negative(self, api_client):
        """Негативный тест: обновление несуществующего проекта."""
        non_existent_id = fake.uuid4()
        payload = {"title": "ShouldNotWork"}
        
        response = api_client.update_project(non_existent_id, payload)
        
        assert response.status_code == 404

    # ==================== GET /api-v2/projects/{id} ====================
    def test_get_project_positive(self, api_client, created_project):
        """Позитивный тест: получение информации о существующем проекте."""
        project_id = created_project
        
        response = api_client.get_project(project_id)
        
        assert response.status_code == 200
        data = response.json()
        assert data.get("id") == project_id
        assert "title" in data

    def test_get_project_negative(self, api_client):
        """Негативный тест: запрос несуществующего проекта."""
        non_existent_id = fake.uuid4()
        
        response = api_client.get_project(non_existent_id)
        
        assert response.status_code == 404
