import requests
import re
import redis
import time
import os

r = redis.Redis(host='redis', port=6379)

GITHUB_API = "https://api.github.com/search/repositories"

HEADERS = {}
TOKEN = os.getenv("GITHUB_TOKEN")

if TOKEN:
    HEADERS["Authorization"] = f"token {TOKEN}"


def get_top_repos():
    params = {
        "q": "language:python language:java",
        "sort": "stars",
        "order": "desc",
        "per_page": 10
    }
    response = requests.get(GITHUB_API, params=params, headers=HEADERS)
    return response.json().get("items", [])


def split_words(name):
    words = name.split("_")
    final = []

    for word in words:
        final += re.findall(r'[A-Z]?[a-z]+', word)

    return [w.lower() for w in final if w]


def extract_python_functions(code):
    return re.findall(r'def (\w+)\(', code)


def extract_java_methods(code):
    return re.findall(r'(?:public|private|protected)?\s+\w+\s+(\w+)\(', code)


def process_repo(repo):
    url = repo["html_url"]
    print(f"[Miner] Procesando: {url}")

    try:
        raw_url = url.replace("github.com", "raw.githubusercontent.com") + "/main/README.md"
        res = requests.get(raw_url)
        code = res.text
    except:
        return

    functions = extract_python_functions(code)
    methods = extract_java_methods(code)

    names = functions + methods

    for name in names:
        words = split_words(name)
        for word in words:
            r.lpush("words", word)


def run():
    while True:
        repos = get_top_repos()

        for repo in repos:
            process_repo(repo)

        time.sleep(5)


if __name__ == "__main__":
    run()