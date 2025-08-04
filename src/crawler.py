from src.config import DEFAULT_HEADERS, RAW_HTML_DIR, MAIN_TEXT_DIR
def fetch_and_save(url):

    import requests
    import os
    from bs4 import BeautifulSoup
    from urllib.parse import urlparse

    try:
        response = requests.get(url,headers = DEFAULT_HEADERS,timeout = 10)
        response.raise_for_status()
        html = response.text
        soup = BeautifulSoup(html,"html.parser")#"html.parser"表示让程序用html解释器
        #保存html文件
        os.makedirs(RAW_HTML_DIR,exist_ok=True)#创建目录,exist_ok=True让即使有了目录也不报错
        domain = urlparse(url).netloc#提取域名
        name = domain.replace(".", "_")#构造文件名称
        with open(f"{RAW_HTML_DIR}/{name}.html","w",encoding="utf-8") as f:
            f.write(html)
        #提取出正文
        divs = soup.find_all("div")#找出所有带div标签的
        if divs:
            main_text = max(divs, key=lambda d: len(d.get_text(strip=True)))#提取出正文，通过比较列表中所有去空格后文本的长度，lambda表示比数值大小
            main_text = main_text.get_text(strip=True)#去空格正文
            os.makedirs(MAIN_TEXT_DIR,exist_ok=True)#创建目录
            with open(f"{MAIN_TEXT_DIR}/{name}.main.txt","w",encoding="utf-8") as f:
                f.write(main_text)  #保存正文
        return None
    except requests.exceptions.RequestException as e:
        print("请求失败",e)

