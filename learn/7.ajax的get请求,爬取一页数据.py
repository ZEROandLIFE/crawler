import urllib.request
import urllib.parse
import json
url='https://movie.douban.com/j/chart/top_list?type=11&interval_id=100%3A90&action=&start=0&limit=20'
headers={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0'
}
request=urllib.request.Request(url=url,headers=headers)
response=urllib.request.urlopen(request)
content=response.read().decode('utf-8')

# print(content)
pretty_content = json.loads(content)
 
# 使用 json.dumps() 格式化输出，indent=4 表示缩进 4 个空格
pretty_json = json.dumps(pretty_content, indent=4, ensure_ascii=False)  # ensure_ascii=False 避免中文被转义
# print(pretty_json)

fp=open('douban.json','w',encoding='utf-8')
fp.write(pretty_json)
fp.close()
# 或者写成,这种会自动帮你关闭这个文件
# with open('douban.json','w',encoding='utf-8') as fp:
#     fp.write(pretty_json)

    