import os
from flask import Flask, render_template
import requests

app = Flask(__name__)
GITHUB_USERNAME = "isshin0708"

@app.route("/")
def index():
    url = f"https://api.github.com/users/{GITHUB_USERNAME}/repos"
    response = requests.get(url)
    repos = response.json()

    repos = [repo for repo in repos if not repo["fork"]]
    repos.sort(key=lambda x: x["updated_at"], reverse=True)

    return render_template("index.html", repos=repos)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
