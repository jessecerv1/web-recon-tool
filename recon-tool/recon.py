import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

COMMON_PATHS = [
    "/.git/config", "/.env", "/wp-login.php", "/admin",
    "/admin.php", "/phpmyadmin", "/.htaccess", "/config.php",
    "/backup.zip", "/server-status", "/.DS_Store"
]


def get_headers(url):
    try:
        r = requests.get(url, timeout=5, verify=False)
        return dict(r.headers)
    except Exception as e:
        return {"error": str(e)}


def get_robots_and_sitemap(url):
    results = {}
    for path in ["/robots.txt", "/sitemap.xml"]:
        try:
            r = requests.get(urljoin(url, path), timeout=5, verify=False)
            results[path] = r.text[:1000] if r.status_code == 200 else f"Not found ({r.status_code})"
        except Exception as e:
            results[path] = f"Error: {e}"
    return results


def check_common_files(url):
    found = []
    for path in COMMON_PATHS:
        try:
            r = requests.get(urljoin(url, path), timeout=5, verify=False)
            if r.status_code == 200:
                found.append({"path": path, "status": r.status_code})
        except Exception:
            pass
    return found


def get_page_meta(url):
    try:
        r = requests.get(url, timeout=5, verify=False)
        soup = BeautifulSoup(r.text, "html.parser")
        title = soup.title.string if soup.title else "N/A"
        meta_tags = [str(tag) for tag in soup.find_all("meta")]
        return {"title": title, "meta_tags": meta_tags[:10]}
    except Exception as e:
        return {"error": str(e)}


def run_recon(url):
    return {
        "headers": get_headers(url),
        "robots_sitemap": get_robots_and_sitemap(url),
        "exposed_files": check_common_files(url),
        "page_info": get_page_meta(url),
    }
