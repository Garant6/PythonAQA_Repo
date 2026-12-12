import requests


class ProjectApi:
    def __init__(self, base_url, token):
        self.base_url = base_url.rstrip('/')
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

    def create_project(self, payload: dict) -> requests.Response:
        url = f"{self.base_url}/api-v2/projects"
        return requests.post(url, json=payload, headers=self.headers)

    def update_project(self, project_id: str, payload: dict) -> requests.Response:
        url = f"{self.base_url}/api-v2/projects/{project_id}"
        return requests.put(url, json=payload, headers=self.headers)

    def get_project(self, project_id: str) -> requests.Response:
        url = f"{self.base_url}/api-v2/projects/{project_id}"
        return requests.get(url, headers=self.headers)
