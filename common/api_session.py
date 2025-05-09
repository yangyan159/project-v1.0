
# api_session.py
import requests

class ApiSession:
    def __init__(self, base_url):
        self.session = requests.Session()
        self.base_url = base_url

    def post(self, endpoint, data=None):
        url = f"{self.base_url}{endpoint}"
        return self.session.post(url, json=data)