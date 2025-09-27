import urllib.request
import urllib.parse
import json
from lxml import etree
import os
import time

def get_request(page):
    base_url = 'https://sc.chinaz.com/tupian/jianzhutupian_'
    url = ''
    if page == 1:
        url = 'https://sc.chinaz.com/tupian/jianzhutupian.html'
    else:
        url = base_url + str(page) + '.html'
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36 Edg/140.0.0.0',
        'Referer': 'https://sc.chinaz.com/tupian/'  # 添加Referer
    }
    
    request = urllib.request.Request(url=url, headers=headers)
    return request

def get_content(request):
    response = urllib.request.urlopen(request)
    content = response.read().decode('utf-8')
    return content

def download_image(img_url, filename):
    """使用完整请求头下载单张图片"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            'Referer': 'https://sc.chinaz.com/',  # 重要：添加来源页
            'Accept': 'image/webp,image/apng,image/*,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Sec-Fetch-Dest': 'image',
            'Sec-Fetch-Mode': 'no-cors',
            'Sec-Fetch-Site': 'cross-site'
        }
        
        # 方法1：使用Request对象下载
        request = urllib.request.Request(url=img_url, headers=headers)
        response = urllib.request.urlopen(request)
        img_data = response.read()
        
        # 确保目录存在
        os.makedirs('./14pictures/', exist_ok=True)
        
        # 保存图片
        with open(filename, 'wb') as f:
            f.write(img_data)
        
        print(f'下载成功: {filename}')
        return True
        
    except Exception as e:
        print(f'下载失败 {filename}: {e}')
        return False

def download(content):
    tree = etree.HTML(content)
    name_list = tree.xpath('//div[@class="container"]//div//div/img/@alt')
    src_list = tree.xpath('//div[@class="container"]//div//div/img/@data-original')
    
    print(f'找到 {len(name_list)} 张图片')
    
    success_count = 0
    for i in range(len(name_list)):
        # 处理图片URL
        img_url = 'https:' + src_list[i] if src_list[i].startswith('//') else src_list[i]
        
        # 处理文件名（移除非法字符）
        safe_name = "".join(c for c in name_list[i] if c.isalnum() or c in (' ', '-', '_')).rstrip()
        filename = f'./14pictures/{safe_name}.jpg'
        
        print(f'正在下载 ({i+1}/{len(name_list)}): {name_list[i]}')
        print(f'图片URL: {img_url}')
        
        # 下载图片
        if download_image(img_url, filename):
            success_count += 1
        
        # 添加延时，避免请求过快
        time.sleep(1)
    
    print(f'下载完成: 成功 {success_count}/{len(name_list)} 张图片')

if __name__ == '__main__':
    # 创建图片目录
    os.makedirs('./14pictures/', exist_ok=True)
    
    start = 1
    end = 1  # 先测试1页，成功后再增加
    
    for page in range(start, end + 1):
        print(f'正在爬取第 {page} 页...')
        
        try:
            request = get_request(page)
            content = get_content(request=request)
            download(content=content)
            
            # 页间延时
            time.sleep(2)
            
        except Exception as e:
            print(f'第 {page} 页爬取失败: {e}')
            continue