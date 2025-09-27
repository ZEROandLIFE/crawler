import urllib.request
import urllib.parse
import json
from lxml import etree
def get_request(page):
    base_url='https://sc.chinaz.com/tupian/jianzhutupian_'
    url=''
    if page==1:
        url='https://sc.chinaz.com/tupian/jianzhutupian.html'
    else:
        url=base_url+str(page)+'.html'
    headers={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0',
        'referer':'https://sc.chinaz.com'
    }
    request=urllib.request.Request(url=url,headers=headers)
    return request

def get_content(request):
    response=urllib.request.urlopen(request)
    content=response.read().decode('utf-8')
    return content

def download(content):
    tree=etree.HTML(content)
    name_list=tree.xpath('//div[@class="container"]//div//div/img/@alt')
    src_list=tree.xpath('//div[@class="container"]//div//div/img/@data-original')
    headers={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0',
        'referer':'https://sc.chinaz.com'
    }
    print(len(name_list),len(src_list))
    for num in range(len(name_list)): 
        url='https:'+src_list[num]
        print(name_list[num],url)
    #    严重局限性！！！urlretrieve不能携带headers，可能会被认为是爬虫，导致下载失败
        # urllib.request.urlretrieve(url=url,filename='./14pictures/'+name_list[num]+'.jpg')
        # # # 用上面这个要加时间间隔
        # import time
        # import random

# # 生成 0.5 到 2 之间的随机浮点数，并保留 1 位小数
#         random_num = round(random.uniform(0.5, 2), 1)
#         print(random_num)  # 示例输出：1.3
#         time.sleep(random_num)
        # 可以使用request下载
        request=urllib.request.Request(url=url,headers=headers)
        response=urllib.request.urlopen(request)
        content=response.read()
        filename='./14pictures/'+name_list[num]+'.jpg'
        with open (filename,'wb') as f:
            f.write(content)


if __name__=='__main__':
    start=1
    end=3
    for page in range(start,end+1):
        request=get_request(page)
        content=get_content(request=request)
        download(content=content)

