from locust import HttpUser, task, between
from decouple import config


class WebsiteUser(HttpUser):
    wait_time = between(1, 5)
    host = config("HOST")

    @task
    def index_page(self):
        with self.client.get("/", catch_response=True) as response:
            if response.status_code != 200:
                response.failure("Failed to load index page")

    def on_start(self):
        # Simulate user login.
        credentials = {
            "username": config("USERNAME"),
            "password": config("PASSWORD"),
        }
        response = self.client.post("/api/token/", json=credentials)
        response_json = response.json()
        if response.status_code == 200:
            access_token = response_json.get("access")
            self.client.headers["Authorization"] = f"Bearer {access_token}"
        else:
            print("Login failed.")

    def on_stop(self):
        # Simulate user logout.
        print("Logging out...")
