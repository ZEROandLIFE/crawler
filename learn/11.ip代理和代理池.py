import urllib.request
import urllib.parse
import random

# url='https://www.baidu.com'
url='http://httpbin.org/ip'
headers={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0'
}
request=urllib.request.Request(url=url,headers=headers)
# 获取handler对象
proxies_pool=[
    {'http': '8.130.54.67:3128'},
    {'http': '8.130.54.67:3128'},
    {'http': '8.130.54.67:3128'},
    {'http': '8.130.54.67:3128'}
]
# proxies={
#     'http': '8.130.54.67:3128'#反正写的时候能用'120.26.52.35:3333'
# }
proxies=random.choice(proxies_pool)

handler=urllib.request.ProxyHandler(proxies=proxies)
# 获取opener对象
opener=urllib.request.build_opener(handler)
# 调用open方法
response=opener.open(request)

content=response.read().decode('utf-8')
print(content)