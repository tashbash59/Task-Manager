import pytest
from uuid import UUID
from fastapi import status


class TestTasks:

    def test_create_task(self, client):
        """Тест создания задачи"""
        task_data = {
            "title": "Test Task",
            "description": "Test Description",
            "status": "created"
        }
        response = client.post("/tasks/", json=task_data)
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert data["status"] == task_data["status"]
        assert UUID(data["id"])

    def test_get_tasks(self, client):
        """Тест получения списка задач"""
        # Создаем задачу
        task_data = {"title": "Test Task", "description": "Test Description"}
        client.post("/tasks/", json=task_data)

        # Получаем список
        response = client.get("/tasks/")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == task_data["title"]

    def test_get_task(self, client):
        """Тест получения задачи по ID"""
        # Создаем задачу
        task_data = {"title": "Test Task"}
        create_response = client.post("/tasks/", json=task_data)
        task_id = create_response.json()["id"]

        # Получаем задачу
        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == task_data["title"]

    def test_get_nonexistent_task(self, client):
        """Тест получения несуществующей задачи"""
        response = client.get("/tasks/00000000-0000-0000-0000-000000000000")
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_update_task(self, client):
        """Тест обновления задачи"""
        # Создаем задачу
        task_data = {"title": "Original Title"}
        create_response = client.post("/tasks/", json=task_data)
        task_id = create_response.json()["id"]

        # Обновляем задачу
        update_data = {"title": "Updated Title", "status": "in_progress"}
        response = client.put(f"/tasks/{task_id}", json=update_data)
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["title"] == update_data["title"]
        assert data["status"] == update_data["status"]

    def test_delete_task(self, client):
        """Тест удаления задачи"""
        # Создаем задачу
        task_data = {"title": "Task to delete"}
        create_response = client.post("/tasks/", json=task_data)
        task_id = create_response.json()["id"]

        # Удаляем задачу
        response = client.delete(f"/tasks/{task_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Проверяем, что задача удалена
        get_response = client.get(f"/tasks/{task_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_nonexistent_task(self, client):
        """Тест удаления несуществующей задачи"""
        response = client.delete("/tasks/00000000-0000-0000-0000-000000000000")
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_task_validation(self, client):
        """Тест валидации данных задачи"""
        # Слишком длинное название
        invalid_data = {"title": "A" * 101}
        response = client.post("/tasks/", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_task_status_enum(self, client):
        """Тест валидации статуса задачи"""
        invalid_data = {"title": "Test", "status": "invalid_status"}
        response = client.post("/tasks/", json=invalid_data)
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY