from locust import HttpUser, task, between
import random

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.users = [f"user_{i}" for i in range(1, 100)]

    @task
    def view_my_events(self):
        user = random.choice(self.users)
        self.client.get(
            f"/my-events?user={user}",
            name="/my-events"
        )
