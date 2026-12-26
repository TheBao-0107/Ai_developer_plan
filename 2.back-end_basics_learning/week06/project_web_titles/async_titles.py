# W6D7 · 并发获取十个网页的标题并计时
# 在下面写你的代码
import httpx
from time import perf_counter
import asyncio
from httpx import AsyncClient

# 这种非JSON形式的文件怎么读取呢？
url_list = ["https://books.toscrape.com/catalogue/category/books/travel_2/index.html",
            "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
            "https://books.toscrape.com/catalogue/category/books/classics_6/index.html",
            "https://books.toscrape.com/catalogue/category/books/philosophy_7/index.html",
            "https://books.toscrape.com/catalogue/category/books/fiction_10/index.html",
            "https://books.toscrape.com/catalogue/category/books/music_14/index.html",
            "https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html",
            "https://books.toscrape.com/catalogue/category/books/science_22/index.html",
            "https://books.toscrape.com/catalogue/category/books/poetry_23/index.html",
            "https://books.toscrape.com/catalogue/category/books/history_32/index.html"]


async def test_print_title(url):
    print(f"开始 {url}")
    async with httpx.AsyncClient() as client:
        html = (await client.get(url)).text
        print(f"收到 {url}")
        title = html.split("<title>", 1)[1].split("</title>", 1)[0].strip()
        print(url)
        print(" ".join(text.strip() for text in title.split("\n")))


async def async_print_title(url_list: list[str]):
    async with httpx.AsyncClient() as client:
        begin_time = perf_counter()
        # response_list = await asyncio.gather(client.get(url_list[0]), client.get(url_list[1]), client.get(url_list[2]),
        #                                      client.get(url_list[3]), client.get(url_list[4]), client.get(url_list[5]),
        #                                      client.get(url_list[6]), client.get(url_list[7]), client.get(url_list[8]),
        #                                      client.get(url_list[9]))
        response_list = await asyncio.gather(*[client.get(url) for url in url_list])
    for index in range(len(response_list)):
        print(url_list[index])
        print(" ".join(text.strip() for text in
                       response_list[index].text.split("<title>", 1)[1].split("</title>", 1)[0].strip().split("\n")))
    print(f"异步获取 {len(url_list)} 页共用 {perf_counter() - begin_time} 秒")


# asyncio.run(test_print_title('https://books.toscrape.com/catalogue/category/books/travel_2/index.html'))
asyncio.run(async_print_title(url_list))
