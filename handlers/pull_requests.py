
import os
import requests

TOKEN = os.getenv("TOKEN")
HEADERS = {'Authorization': f'Bearer {TOKEN}'}

def get_pull_requests(state="open"):
    response = requests.get("https://api.github.com/repos/.../pulls")
    prs = response.json()
    # Now the state parameter is used
    return [pr for pr in prs if pr["state"] == state]