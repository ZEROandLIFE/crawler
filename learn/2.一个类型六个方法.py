import urllib.request
url='http://www.baidu.com'
response=urllib.request.urlopen(url)
# response类似水管，请求来的东西只能用一次。不能反复用，要不就直接存起来反复用

# print(type(response))#<class 'http.client.HTTPResponse'>

# content1=response.read().decode('utf-8')#一字节一字节去读，全读完返回
# print(content1)
# print(type(content1))#<class 'str'>

# content2=response.read(100).decode('utf-8')#返回read数字字节长，注意这个里面不能放变量，会报错
# print(content2)
# print(type(content2))#<class 'str'>

# content3=response.readline().decode('utf-8')#读一行
# print(content3)
# print(type(content3))#<class 'str'>

# content4=response.readlines()#一行一行读完
# print(content4)
# print(type(content4))#<class 'list'>

# response.read() 返回的是 bytes 类型，所以可以调用 .decode('utf-8')
# response.readlines() 返回的是 list 类型（包含多行字节串），所以不能直接调用 .decode()
# 正确做法应该是将lines变成多个line然后decode

# 返回状态码 200正常
# print(response.getcode())

# 返回你访问的url地址
# print(response.geturl())

# 获取一些状态信息和响应头
print(response.getheaders())



