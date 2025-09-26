import urllib.request
url="https://www.dangdang.com/"

response=urllib.request.urlopen(url)
content=response.read().decode('gbk')#utf-8
print (content)
response.close()
