def fetch_and_save(url,html_save_dir = "./data/raw_html",main_save_dir ="./data/raw_main_text" ):

    import requests
    import os
    from bs4 import BeautifulSoup

    url = "https://www.example.com"
    headers = {
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
        "Accept-Language":"zh-CN,zh;q=0.9",
        "Accept":"*/*"
    }
    try:
        response = requests.get(url,headers = headers,timeout = 10)
        response.raise_for_status()
        html = response.text
        soup = BeautifulSoup(html,"html.parser")#"html.parser"表示让程序用html解释器
        #保存html文件
        os.makedirs(html_save_dir,exist_ok=True)#创建目录,exist_ok=True让即使有了目录也不报错
        name = url.split("/").replace(".","_")#构造文件名称
        with open(f"{html_save_dir}/{name}.html","w",encoding="utf-8") as f:
            f.write(html)
        #提取出正文
        divs = soup.find.all("div")#找出所有带div标签的
        if divs:
            main_text = max(divs, key=lambda d: len(d.get_text(strip=True)))#提取出正文，通过比较列表中所有去空格后文本的长度，lambda表示比数值大小
            main_text = main_text.get_text(strip=True)#去空格正文
            with open(f"{main_save_dir}/{name}.main.txt","w",encoding="utf-8") as f:
                f.write(main_text)  #保存正文
        return None
    except requests.exceptions.RequestException as e:
        print("请求失败",e)

