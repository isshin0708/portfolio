import os
from flask import Flask, render_template
import requests

app = Flask(__name__)
GITHUB_USERNAME = "isshin0708"

@app.route("/")
def index():
    url = f"https://api.github.com/users/{GITHUB_USERNAME}/repos"
    response = requests.get(url)

    print(response.status_code)
    print(response.text)

    repos = response.json()

    if isinstance(repos, list):
        repos = [
            repo for repo in repos
            if isinstance(repo, dict) and not repo.get("fork", False)
        ]

        repos.sort(
            key=lambda x: x.get("updated_at", ""),
            reverse=True
        )
    else:
        repos = []

    return render_template("index.html", repos=repos)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)