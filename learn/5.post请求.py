import urllib.request
import urllib.parse
import json
url='https://fanyi.baidu.com/sug'
headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0'}
data={
    'kw':'joker'
}
#post请求的参数必须进行编码,而且还要后半部分
data=urllib.parse.urlencode(data).encode('utf-8')
# post请求的参数不能直接拼接在url后面，而是要放在data里面
request=urllib.request.Request(url=url,data=data,headers=headers)

response=urllib.request.urlopen(request)

content=response.read().decode('utf-8')
# print(content)
#这里返回的content是一个json格式的文件，所以要引入json包
obj=json.loads(content)
# 使用 json.dumps() 格式化输出，indent=4 表示缩进 4 个空格
# ensure_ascii=False 避免中文被转义
obj=json.dumps(obj,indent=4,ensure_ascii=False)
print(obj)


