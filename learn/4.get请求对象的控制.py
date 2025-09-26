import urllib.request
import urllib.parse
url="https://movie.douban.com/top250"
# url的组成
# 端口号：http80 https443 mysql3306 oracle1521 redis6379 mongodb 27017

headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0'}
# 因为urlopen方法中不能存储字典，所以headers不能传递进去
# 请求对象的定制
request=urllib.request.Request(url=url,headers=headers)

# 定制好后，打开的不再是原来的url，而是你定制好的request
response =urllib.request.urlopen(request)
content=response.read().decode('utf-8')
print(content)

# 有的后面会带&以及其他的内容，需要以下函数处理
# 单个名字的直接使用
url_ex=urllib.parse.quote('周杰伦')
print(url_ex)#   %E5%91%A8%E6%9D%B0%E4%BC%A6
# 多个的用
data={
   'wd':'周杰伦',
   'sex':'男'
}
url_exx=urllib.parse.urlencode(data)
print(url_exx)#wd=%E5%91%A8%E6%9D%B0%E4%BC%A6&sex=%E7%94%B7
