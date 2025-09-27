import urllib.request
import urllib.parse
from lxml import etree
url='http://www.baidu.com'
headers={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0'
}
request=urllib.request.Request(url=url,headers=headers)
response=urllib.request.urlopen(request)
content=response.read().decode('utf-8')
# 解析网络的用HTML
tree=etree.HTML(content)
result=tree.xpath('//input[@id="su"]/@value')
print(result)