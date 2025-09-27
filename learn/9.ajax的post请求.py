import urllib.request
import urllib.parse
import json
# x-requested-with XMLHttpRequest判断是ajax的核心对象
url='https://www.mcdonalds.com.cn/ajaxs/search_by_keywords'#麦当劳餐厅
headers={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0',
    'cookie':'ARRAffinity=63d50692f07c5e72749eac6d09e5ef6313391debbdc58f900362bbaa6abdbd51; ARRAffinitySameSite=63d50692f07c5e72749eac6d09e5ef6313391debbdc58f900362bbaa6abdbd51; _ga_H0FLFLQXE1=GS2.1.s1758868166$o1$g0$t1758868166$j60$l0$h0; sajssdk_2015_cross_new_user=1; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219984b656ff466-01ba04b0d971ff8-4c657b58-1821369-19984b65700109d%22%2C%22%24device_id%22%3A%2219984b656ff466-01ba04b0d971ff8-4c657b58-1821369-19984b65700109d%22%2C%22props%22%3A%7B%22%24latest_referrer%22%3A%22https%3A%2F%2Fcn.bing.com%2F%22%2C%22%24latest_referrer_host%22%3A%22cn.bing.com%22%2C%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; _ga=GA1.3.1763454999.1758868166; _gid=GA1.3.1870524427.1758868167; _gat_UA-49420844-1=1'
}
data={
    'keywords' :'苏州',
    'city':'苏州市',
    'location[info]' :'OK',
    'location[position][lng]' :'120.383934',
    'location[position][lat]' :'31.355572'
}
data=urllib.parse.urlencode(data).encode('utf-8')

request=urllib.request.Request(url=url,data=data,headers=headers)
response=urllib.request.urlopen(request)
content=response.read().decode('utf-8')
content=json.loads(content)
pretty_content=json.dumps(content,indent=4,ensure_ascii=False)
print(pretty_content)

