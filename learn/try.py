import urllib.request
import urllib.parse
import json
import gzip

url = 'https://fanyi.baidu.com/v2transapi'

# 简化请求头，移除不必要的部分
headers = {
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "Acs-Token": "1758736806376_1758796950107_ZZKU+/QmCVgqqGvUJ7PSqPTV5puBfAhjZTY7cArpvs4fIeEtR1w38nAto1DohpQty2qVS19UxXbNzQvwMgbLXCEYoQ/+a9PSHTQ/ye5MXuFt0QQL4nEZcxyQ3tDOf7fKEWtFNVn1EcoZANJqVfnG0Quyd9k9aP8YYKWPYRNkTBggUidBVN8QnKyJ3BbKoXxj9AJKMMrmop+id+Vd1tjZP0yHuiZCQfNxbhKLEIkzG7erPpGUcD2efxDhqAZ2D4Xd1KIYQFXsPUBfTU7ZPInMCqaE+9pPKq9EQh63lOljXE56Jepd9vNer2wb9RTX1yvyfV2wR0aS7HTtqErbps+Sw9L3Tga9CfCiiyTk1jmvOGBCdV67OaVlI9u/98m6MYY6jJWtjBScFN+bGu/ipn1+MUjGxa5Mv83iknMhigpz6xErJs03Ga1VSM69GM1G9OA31LVtOf6nhmUkS+cK6XopRJhUFJymYhEvxvlqaN6VA0jCRRWoqxkpLW0Wv113vBC4",
    "Connection": "keep-alive",
    "Content-Length": "208",
    "Content-Type": "application/json",
    "Cookie": "__bid_n=18b0805178f13286b79537; BAIDU_WISE_UID=wapp_1735566221030_881; ZFY=VVnF1Nq5GzDgSZdVxzYp6cn0b8nYsXiJ80WcK2A:AX4k:C; BIDUPSID=ED6F08809C724EE803EA88B56BA5F804; PSTM=1741787487; BDUSS=1ItUjNHWkFHYXMzLTFuSndLVGF4MGtHRy1LTTJBV281VWxtflNHZFBFcWdmUDVuSUFBQUFBJCQAAAAAAQAAAAEAAAB3qZJIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAKDv1meg79ZnS; BDUSS_BFESS=1ItUjNHWkFHYXMzLTFuSndLVGF4MGtHRy1LTTJBV281VWxtflNHZFBFcWdmUDVuSUFBQUFBJCQAAAAAAQAAAAEAAAB3qZJIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAKDv1meg79ZnS; BAIDUID=DAE554662E16114362C794A99E32AEF4:FG=1; BAIDUID_BFESS=DAE554662E16114362C794A99E32AEF4:FG=1; H_PS_PSSID=63147_64647_64818_64814_64840_64867_64872_64900_64927_64969_64986_65006_65018_65079_65130_65139_65192_65204_65228_65249_65258_65273_65311_65327_65383_65361_65367_65416_65455_65452; AIT_PERSONAL_VERSION=1; AIT_ENTERPRISE_VERSION=1; ab_sr=1.0.1_ZDFkY2E0MDFlNjdkZjg2NDc3MjIwYWE1MzM2MTVkNTU5ZGUxMTE5NTkzZmQ3ZTEzMzIzMmZiZDNkNmZhNDllYWFhYTVkZmYwMTU1OWUyYTZmN2E1Y2Q4YjhjN2U0MzY0NzU1MWMxN2ViODRlZGMxYWJhM2M0MzQ3NzcwMjljZTgxYzAyMTg5MzZlYzg5NjFlYzJjYTAxM2Q3MmQ5NmRlNg==; RT=\"z=1&dm=baidu.com&si=d8a18b96-03d9-4858-9677-18721221ca0d&ss=mfzaafeu&sl=1&tt=ls&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=1dx\"",
    "Host": "fanyi.baidu.com",
    "Origin": "https://fanyi.baidu.com",
    "Referer": "https://fanyi.baidu.com/mtpe-individual/transText?query=joker&lang=en2zh",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0",
    "accept": "text/event-stream",
    "sec-ch-ua": "\"Chromium\";v=\"140\", \"Not=A?Brand\";v=\"24\", \"Microsoft Edge\";v=\"140\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\""
}

# v2transapi接口需要不同的数据格式
data={
    "corpusIds": "[]",
    "detectLang":  "" ,
    "domain" :  "ai_advanced" ,
    "from" :  "en" ,
    "isAi" :  "true" ,
    "isIncognitoAI" :  "false" ,
    "milliTimestamp" :  "1758796950203" ,
    "needPhonetic" :  "false" ,
    "query" :  "joker" ,
    "sseStartTime" :  "1758796950103" ,
    "to" :  "zh"
}

try:
    # 使用urlencode格式（不是json）
    post_data = urllib.parse.urlencode(data).encode('utf-8')
    request = urllib.request.Request(url=url, data=post_data, headers=headers)
    
    response = urllib.request.urlopen(request)
    
    # 处理可能的gzip压缩
    content_encoding = response.headers.get('Content-Encoding', '')
    raw_data = response.read()
    
    if 'gzip' in content_encoding:
        # 解压缩gzip数据
        decompressed_data = gzip.decompress(raw_data)
        content = decompressed_data.decode('utf-8')
    else:
        content = raw_data.decode('utf-8')
    
    print("响应内容:")
    print(content)
    
    # 解析JSON
    obj = json.loads(content)
    print("\n解析后的JSON:")
    print(json.dumps(obj, indent=2, ensure_ascii=False))
    
except Exception as e:
    print(f"错误: {e}")