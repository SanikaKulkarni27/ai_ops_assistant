import requests

def search_repos(language="python", limit=3):
    url = "https://api.github.com/search/repositories"
    params = {
        "q": f"language:{language}",
        "sort": "stars",
        "order": "desc",
        "per_page": limit
    }
    res = requests.get(url, params=params, timeout=10)
    res.raise_for_status()
    data = res.json()

    repos = []
    for item in data.get("items", [])[:limit]:
        repos.append({
            "name": item["full_name"],
            "stars": item["stargazers_count"],
            "url": item["html_url"]
        })

    return repos
