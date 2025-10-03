
import os
import requests

TOKEN = os.getenv("TOKEN")
HEADERS = {'Authorization': f'Bearer {TOKEN}'}

def get_pull_requests(state="open"):
    response = requests.get(
        "https://api.github.com/repos/.../pulls",
        headers=HEADERS
    )
    prs = response.json()
    return [pr for pr in prs if pr["state"] == state]