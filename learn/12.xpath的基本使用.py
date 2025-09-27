import urllib.request
import urllib.parse
import random
from lxml import etree
# xpath解析
# 可以解析本地文件， 
# etree.parse()
# 也可以解析服务器响应的数据 response.read().decode()
# etree.HTML()
#  本地解析
tree=etree.parse('12.xpath的基本使用.html')
# print(tree)
# tree.xpath('xpath路径')
# 1.路径查询
#     //：查询所有子孙节点，不考虑层级关系
#     /：找直接子节点
# 查找ul下面的li
# li_list=tree.xpath('//body//ul/li')#要么一层层找。要么直接找 #9
# li_list=tree.xpath('//li')#9
# li_list=tree.xpath('//ul') #3
# li_list=tree.xpath('/ul')#0
# print(li_list)
# print(len(li_list))


# 2.谓词查询
#     //div[@id]
#     //div[@id="maincontent"]

# 查找所有有id属性的li标签  /text()又来获取标签内的内容
# li_list=tree.xpath('//ul/li[@id]/text()')#3
# print(li_list)
# print(len(li_list))

# 找到id为1的,注意单引号里面套双引号
# li_list=tree.xpath('//ul/li[@id="1"]/text()')#3
# print(li_list)
# print(len(li_list))


# 3.属性查询
#     //@class
#查找到id为1的li标签的class的属性值
# li=tree.xpath('//ul/li[@id="1"]/@class')
# print(li) #['l6']
# print(len(li))

# 4.模糊查询
#     //div[contains(@id,"he")]
#     //div[starts-with(@id,"he")]

# li_list=tree.xpath('//ul/li[contains(@id,"s")]/text()')
# print(li_list)#['2', '3', 'd', 'j']
# print(len(li_list)) #4

# li_list=tree.xpath('//ul/li[starts-with(@id,"a")]/text()')
# print(li_list) #['3', 'd']
# print(len(li_list))


# 6.逻辑运算
#     //div[@id="head"and @class="s_down"]
#     //title| //price
# 查询id=2，class=l2的li标签
# li=tree.xpath('//ul/li[@id="2" and @class="l2"]/text()')
# print(li) 
# print(len(li))

# li_list=tree.xpath('//ul/li[@id="1"|@id="2"]/text()')#不能这样写
li_list=tree.xpath('//ul/li[@id="1"]/text()|//ul/li[@id="2"]/text()')#只能这样写
print(li_list) 
print(len(li_list))


# xpath基本语法：
# 1.路径查询
#     //：查询所有子孙节点，不考虑层级关系
#     /：找直接子节点
# 2.谓词查询
#     //div[@id]
#     //div[@id="maincontent"]
# 3.属性查询
#     //@class
# 4.模糊查询
#     //div[contains(@id,"he")]
#     //div[starts-with(@id,"he")]
# 5.内容查询
#     //div/h1/text()
# 6.逻辑运算
#     //div[@id="head"and @class="s_down"]
#     //title| //price