import httpx

print(httpx.__version__)
with httpx.Client() as client:
    response = client.get("https://books.toscrape.com/")
    html = response.text

print(html[:500])