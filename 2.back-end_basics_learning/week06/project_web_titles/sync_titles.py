# W6D6 · 同步获取十个网页的标题并计时
# 在下面写你的代码
import httpx
from time import perf_counter


def print_title(url_lis: list[str]):
    with httpx.Client() as client:
        begin_time = perf_counter()
        for url in url_lis:
            # test = "<head><title>  周末书单 | 城西店  </title></head> \n <body><h1>本周推荐</h1></body>"
            # title = test.split("title>")[1][:-2].strip()
            html = client.get(url).text
            title = html.split("<title>", 1)[1].split("</title>", 1)[0].strip()
            print(url)
            # print(title)
            # 如果要整理成单行打印，可以用下面的方式
            print(" ".join(text.strip() for text in title.split("\n")))
        print(f"同步获取 {len(url_lis)} 页共用 {perf_counter() - begin_time} 秒")


print_title(["https://books.toscrape.com/catalogue/category/books/travel_2/index.html",
             "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html",
             "https://books.toscrape.com/catalogue/category/books/classics_6/index.html",
             "https://books.toscrape.com/catalogue/category/books/philosophy_7/index.html",
             "https://books.toscrape.com/catalogue/category/books/fiction_10/index.html",
             "https://books.toscrape.com/catalogue/category/books/music_14/index.html",
             "https://books.toscrape.com/catalogue/category/books/fantasy_19/index.html",
             "https://books.toscrape.com/catalogue/category/books/science_22/index.html",
             "https://books.toscrape.com/catalogue/category/books/poetry_23/index.html",
             "https://books.toscrape.com/catalogue/category/books/history_32/index.html"])
