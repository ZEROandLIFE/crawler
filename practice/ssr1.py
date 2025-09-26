import urllib.request
url='https://scrape.center/'
response=urllib.request.urlopen(url)
content=response.read().decode('utf-8')
print (content)
