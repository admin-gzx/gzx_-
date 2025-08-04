# lst = []
# for i in range(100, 1000):
#     if i % 10 == 6 and i % 3 == 0 and i % 5 != 0:
#         lst.append(i)
# print('共有' + str(len(lst)) + '个, 分别是：')
# for i in lst:
#     print(i)

# lst=[]
# for i in range(100,1000):
#     if i%10==6 and i%3==0 and i%5!=0:
#         lst.append(i)
# print('共有'+str(len(lst))+'个,分别是:')
#
# for i in lst:
#     print(i)

# num = input('请输入一个不超过5位的正整数：')
# a=int(num)
#
# while(a!=0):
#     num1=a%10
#     print(num1)
#     a=a//10


# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{j}*{i}={j*i}",end="\t")
#     print()
#

# name_list=['zhangshan','lisi']
# print(name_list)
# name_list.append('xiao')
# print(name_list)
# print(len(name_list))
# name_list.sort()
# print(name_list)
# name_list.clear()
# print(name_list)


# print(type(name_list))


# def add(x,y):
#     return x+y
#
#
# print(add(1, 2))


#100-200的素数
num=[]
# for i in range(101,200):
#     for j in range(2,i):
#         if(i%j==0):
#             break
#     else:
#         num.append(i)
# print(num)

#水仙花数
# shui=[]
# for i in range(100,1000):
#     num=i
#     sum=0
#     while num>0:
#         num1=num%10
#         num//=10
#         sum=sum+num1**3
#     if i==sum:
#         shui.append(sum)
# print(shui)
#
# my_dict = {}
# my_dict['name'] = 'Alice'
# my_dict['age'] = 30
# print(my_dict)

# 定义商品信息：二维元组，每个元素包含名称和价格
# cp = (("悠哉游哉", 18), ("人间烟火", 17))
#
# # 显示所有商品的名称和价格
# print("欢迎光临！我们提供以下商品：")
# for i, product in enumerate(cp, start=1):
#     # 序号从1开始，输出2位长度
#     print(f"序号：{i:02d}，{product[0]}：{product[1]}元")
#
# total = 0  # 总金额初始化为0
#
# while True:
#     # 输入商品序号
#     try:
#         num = int(input("请选择商品（输入0结束）："))
#         if num == 0:
#             break  # 输入0则退出循环
#
#         # 检查序号是否有效
#         if 1 <= num <= len(cp):
#             # 获取对应的商品信息
#             product = cp[num - 1]
#             # 输入数量
#             quantity = int(input("请输入数量："))
#             # 累加总金额
#             total += product[1] * quantity
#         else:
#             print("无效的商品序号，请重新输入")
#     except ValueError:
#         print("输入格式错误，请输入数字")
#
# # 输出总计金额
# print(f"应付{total}元")

# f1 = open("C://Users//Administrator//Desktop//红楼梦.txt", "r", encoding='utf-8')
# # 代码开始
# # 初始化存储回目名称的列表
# chapters = []
#
# # 读取文件所有行
# lines = f1.readlines()
#
# # 处理每一行，提取回目名称
# for line in lines:
#     # 去除首尾的空格和换行符
#     stripped_line = line.strip()
#     # 只添加非空行（避免空行被计入）
#     if stripped_line:
#         chapters.append(stripped_line)
#
# # 显示总回数
# total_chapters = len(chapters)
# print(f"共{total_chapters}回")
#
# # 显示前六十回的名称
# print("\n前六十回名称：")
# # 取前60回（如果总回数不足60回则取全部）
# for i in range(min(60, total_chapters)):
#     # 显示回数（从1开始）和回目名称
#     print(f"第{i + 1}回：{chapters[i]}")
# # 代码结束
# f1.close()


# # 打开文件（默认为只读模式）
# file_path = 'C://Users//Administrator//Desktop//红楼梦.txt'
# with open(file_path, 'r',encoding='utf-8') as file:
#     # 执行文件操作，例如读取文件内容
#     file_content = file.read()
#     print(file_content)

#文件在with块结束后会自动关闭，无需显式关闭文件



#
# #使用 csv 模块来写入CSV格式的文件
# import csv
# csv_file_path = 'C://Users//Administrator//Desktop//红楼梦.csv'
#
# data = [['Name', 'Age', 'Occupation'],
#         ['John Doe', 30, 'Engineer'],
#         ['Jane Smith', 25, 'Designer']]
#
# with open(csv_file_path, 'w', newline='') as csvfile:
#     csv_writer = csv.writer(csvfile)
#     csv_writer.writerows(data)



#使用 json模块写入 json的文件，运行这段代码后，会在当前目录下生成一个example.json文件
# import json
#
# json_file_path = 'example.json'
#
# # 定义要写入JSON文件的数据
# data = {"name": "John Doe", "age": 31, "occupation": "Engineer"}
#
# # 写入JSON文件，指定编码为utf-8以支持更多字符
# with open(json_file_path, 'w', encoding='utf-8') as jsonfile:
#     # 添加indent参数使JSON文件格式化显示，更易读
#     json.dump(data, jsonfile, ensure_ascii=False, indent=4) #允许 JSON 文件中直接显示非 ASCII 字符，添加了indent=4参数，使生成的 JSON 文件自动格式化，具有缩进，更易阅读
#
# print(f"数据已成功写入到 {json_file_path}")





# with open('C://Users//Administrator//Desktop//红楼梦.txt', 'r', encoding='utf-8') as file:
#     # 读取文件的代码
#     lines = file.readlines()#
# # lines 现在是一个包含每一行文本的列表
# print(lines)
# # 输出：
# # ['Hello, this is line 1.\n', 'This is line 2.\n', 'And this is line 3.\n']
#
# # 访问特定行
# print(lines[0].strip())  # 输出：Hello, this is line 1.
# print(lines[1])
# print(lines[1].strip())




# with open('C://Users//Administrator//Desktop//红楼梦.txt','r',encoding='utf-8') as file:
#     # line=file.readline()
#     # print(line)
#     # line = file.readline()
#     # print(line)
#     # line = file.readline()
#     # print(line)
#     # line = file.readline()
#     # print(line)
#     ls=file.readlines() #获取每一行
#     for l in ls: #遍历每行
#         print(l.strip()) #打印每一行，并去掉首位的空格 保留句中的空格




# t = (1, 2, 3, 'hqyj', [6, 7, 8])
# for i in t:
#     print(i)
#
# for i in range(len(t)):
#     print(t[i])

# t = (1, 2, 3, 'hqyj', [6, 7, 8])
# print(t[:])
# print(t[::-1])
# print(t[1:5:2])





# t = (1, 2, 3, 'hqyj', [6, 7, 8])
# t[4][0] = 666
# print(t)




# 元组对象不支持项赋值
# 但是元组可以包含可变对象——列表
# 然后对列表项进行赋值修改






# t1 = (11, 2, 13, 4)
# t2 = (6, 12, 88, 10)
# print(t1+t2)
# print(t1*2)
# print(len(t1), len(t2))
# print(max(t1), min(t2))
# print(sum(t1), sum(t2))
# print(t1.index(13))
# print(t2.count(10))
#




# l=[]
# t={3,4,5}
# x=3
# l.append(x)
# print(t)
#
# print(l)






#获取当前时间秒数
# import time
# timestamp=time.time()
# print(timestamp)




#结构化时间
# import time
# struct_time=time.localtime()
# print(struct_time)





#结构化时间转成字符串
# import time
# struct_time=time.localtime()
# time_str=time.strftime("%Y-%m-%d %H:%M:%S", struct_time)
# print(time_str)
#
#
# import random
# def guess_number():
#     number=random.randint(1,100)
#     number_cai=int(input("请输入一个1-100的数字："))
#     while number!=number_cai:
#         if number_cai>number:
#             number_cai=int(input("太大了，请重新输入："))
#         elif number_cai<number:
#             number_cai=int(input("太小了，请重新输入："))
#     print(f"恭喜你才对了")
#
# guess_number()




# def cont_word(file_path): #参数为地址
#     word_count={} #创建列表，用来存储字典
#     with open (file_path,'r',encoding='utf-8') as f: #打开文件，只读模式，设置编码
#         text=f.read().lower() #将文本内容读出并且转成小写
#         words=text.split() #分割单词
#         for word in words: #遍历
#             if word.isalpha():
#                 if word in word_count: #如果匹配到已有单词，那么count+1
#                     word_count[word]+=1
#                 else:
#                     word_count[word]=1 #如果没有在已有的列表中匹配到，那么将新单词加入，并且count赋值为1
#     return word_count #将结果返回
#
# file_path="C://Users//Administrator//Desktop//红楼梦.txt" #修改成直接实际的文件地址
# result=cont_word(file_path) #调用函数，将文件地址传参，将返回值存储在列表
# for word,count in result.items(): #将返回的列表遍历，实际里面的是字典
#     print(f"{word}: {count}") #打印单词：次数字典集
#
#
#

# import random
# import string
#
#
# def generate_password(length=12, use_upper=True, use_digits=True, use_special=True):
#     """
#     生成随机密码
#     :param length: 密码长度（默认12位）
#     :param use_upper: 是否包含大写字母
#     :param use_digits: 是否包含数字
#     :param use_special: 是否包含特殊字符
#     :return: 生成的密码字符串
#     """
#     # 基础字符集（小写字母必选）
#     chars = string.ascii_lowercase
#
#     # 根据选项添加其他字符集
#     if use_upper:
#         chars += string.ascii_uppercase
#     if use_digits:
#         chars += string.digits
#     if use_special:
#         chars += string.punctuation  # 包含!@#$%^&*等特殊字符
#
#     # 确保至少有一种字符集
#     if not chars:
#         raise ValueError("至少需要包含一种字符类型！")
#
#     # 随机选择字符并打乱顺序
#     password = [random.choice(chars) for _ in range(length)]
#     random.shuffle(password)  # 进一步打乱顺序
#
#     return ''.join(password)
#
#
# def main():
#     print("===== 密码生成器 =====")
#     try:
#         # 获取用户输入的密码长度
#         length = int(input("请输入密码长度（建议至少8位）："))
#         if length < 4:
#             print("⚠️ 密码长度过短，已自动调整为4位")
#             length = 4
#
#         # 获取用户对密码复杂度的选择
#         use_upper = input("是否包含大写字母？(y/n，默认y)：").lower() != 'n'
#         use_digits = input("是否包含数字？(y/n，默认y)：").lower() != 'n'
#         use_special = input("是否包含特殊字符？(y/n，默认y)：").lower() != 'n'
#
#         # 生成并显示密码
#         password = generate_password(length, use_upper, use_digits, use_special)
#         print(f"\n✅ 生成的密码：{password}")
#     except ValueError:
#         print("❌ 输入错误，请输入数字！")
#
#
# if __name__ == "__main__":
#     main()
#


# def contact_manager():
#     contacts = []  # 变量名改为复数形式，避免与循环变量冲突
#     while True:
#         print("\n联系人管理")
#         print("1. 添加联系人")
#         print("2. 删除联系人")
#         print("3. 查看所有联系人")
#         print("4. 退出")
#         number = input("请输入你的选择：")
#
#         if number == '1':
#             add_name = input("请输入新增联系人：")
#             # 检查联系人是否已存在（修复判断逻辑）
#             exists = any(c["联系人"] == add_name for c in contacts)
#             if not exists:
#                 add_phone = input("请输入该联系人的电话：")
#                 contacts.append({"联系人": add_name, "电话号码": add_phone})
#                 print(f"已添加联系人：{add_name}")
#             else:
#                 print("该联系人已存在，请重新添加")
#
#         elif number == '2':
#             if not contacts:
#                 print("当前没有任何联系人")
#                 continue
#
#             del_name = input("请输入需要删除的联系人姓名：")
#             found_index = -1
#             for i, c in enumerate(contacts):  # 使用不同变量名c避免冲突
#                 if c["联系人"] == del_name:
#                     found_index = i
#                     break
#
#             if found_index != -1:
#                 deleted = contacts.pop(found_index)
#                 print(f"已删除联系人：{deleted['联系人']}")
#             else:
#                 print(f"找不到名为 {del_name} 的联系人")
#
#         elif number == '3':
#             if not contacts:
#                 print("没有联系人")
#                 continue
#             print("\n所有联系人如下：")
#             # 格式化输出联系人信息，更易读
#             for i, c in enumerate(contacts, 1):
#                 print(f"{i}. 姓名：{c['联系人']}，电话：{c['电话号码']}")
#
#         elif number == '4':
#             print("再见！")
#             break
#
#         else:
#             print("无效选择，请重新输入")
#
#
# contact_manager()
#
# def analyze_text_file(file_path):
#     try:
#         with open(file_path,'r',encoding='utf-8') as file:
#             char_count=0
#             word_count=0
#             line_count=0
#             for  line in file:
#                 print(line)
#                 line_count+=1
#                 char_count+=len(line)
#                 words=line.split()
#                 word_count+=len(words)
#         print(f"文件统计结果:{file_path}")
#         print(f"行数:{line_count}")
#         print(f"单词数：{word_count}")
#         print(f"字符数:{char_count}")
#     except FileNotFoundError:
#         print(f"找不到文件‘{file_path}'")
#     except Exception as e:
#         print(f"处理文件时发生错误:{str(e)}")
#
# test_file="C://Users//Administrator//Desktop//红楼梦.txt"
# analyze_text_file(test_file)


# 字典的创建和操作
student = {
    "姓名": "张三",
    "年龄": 20,
    "专业": "计算机科学",
    "成绩": [85, 92, 78]
}

print(f"学生信息: {student}")
print(f"姓名: {student['姓名']}")
print(f"年龄: {student.get('年龄', '未知')}")

# 添加和修改
student["学号"] = "2023001"
student["年龄"] = 21
print(f"更新后: {student}")

# 遍历字典
for key, value in student.items():
    print(f"{key}: {value}")












