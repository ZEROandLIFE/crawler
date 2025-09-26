import urllib.request
import urllib.parse
import json

def catchDatas(start,limit):
    start=start*limit
    base_url='https://movie.douban.com/j/chart/top_list?type=11&interval_id=100%3A90&action=&'
    data={
        'start':start,
        'limit':limit
    }
    data=urllib.parse.urlencode(data)
    url=base_url+data
    headers={
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0'
    }
    request=urllib.request.Request(url=url,headers=headers)
    response=urllib.request.urlopen(request)
    content=response.read().decode('utf-8')
    pretty_content=json.loads(content)
    pretty_content=json.dumps(pretty_content,indent=4,ensure_ascii=False)

    with open('forDouban_'+str(start)+'.json','w',encoding='utf-8') as fp:
        fp.write(pretty_content)


if __name__ =='__main__':
    start=0
    end=9
    limit=20
    for page in range(start,end+1):
        catchDatas(start=page,limit=limit)

        