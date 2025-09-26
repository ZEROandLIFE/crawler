import urllib.request
# 下载网页
url_page='http://www.baidu.com'
# 需要两个参数，第一个是网页链接，第二个是你下载下来自己命名，同一个名字第二个会覆盖第一次用的
# urllib.request.urlretrieve(url_page,'baidu.html')


# 下载图片，用法一样，url是图片链接就行，名字还是.jpg这类

# 下载视频
url_vedio=""
urllib.request.urlretrieve(url_vedio,"music.mp4")


