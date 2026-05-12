#生成式（推导式）的用法
'''price ={
     'AAPL': 191.88,
    'GOOG': 1186.96,
    'IBM': 149.24,
    'ORCL': 48.44,
    'ACN': 166.89,
    'FB': 208.09,
    
    'SYMC': 21.29
}

#用股票价格大于100的股票名称和价格创建一个新的字典
price2 = {key:value for key,value in price.items() if value>100}
print(price.items())
print(price2.items())
'''

'''
names = ['Alice', 'Bob', 'Charlie', 'David', 'Eve']
courses = ['Chinese','Math','English']

scores = [[None]*len(courses) for _ in range(len(names))]

for row,name in enumerate(names):
    for col,course in enumerate(courses):
        scores[row][col] = float(input(f'请输入{name}的{course}成绩：'))
        print(scores)

'''

'''
import heapq

list1 = [34, 25, 12, 99, 87, 63, 58, 78, 88, 92]
list2 = [
    {'name': 'IBM', 'shares': 100, 'price': 91.1},
    {'name': 'AAPL', 'shares': 50, 'price': 543.22},
    {'name': 'FB', 'shares': 200, 'price': 21.09},
    {'name': 'HPQ', 'shares': 35, 'price': 31.75},
    {'name': 'YHOO', 'shares': 45, 'price': 16.35},
    {'name': 'ACME', 'shares': 75, 'price': 115.65}
]
print(heapq.nlargest(3, list1))
print(heapq.nsmallest(3, list1))
print(heapq.nlargest(2, list2, key=lambda x: x['price']))
print(heapq.nlargest(2, list2, key=lambda x: x['shares']))
print(heapq.nsmallest(2,list2,key = lambda x:x["price"]))
print(heapq.nsmallest(2,list2,key = lambda x:x["shares"]))

'''

"""
迭代工具模块

import itertools

# 产生ABCD的全排列
print(list(itertools.permutations('ABCD')))
# 产生ABCDE的五选三组合
print(list(itertools.combinations('ABCDE', 3)))
# 产生ABCD和123的笛卡尔积
print(list(itertools.product('ABCD', '123')))

# 在文件末尾添加
input("按回车键退出...")
"""

'''
from collections import deque

#创建一个双端队列
dq = deque([1,2,3])

dq.appendleft(0)
print(dq)

dq.append(4)
print(dq)

dq.pop()
print(dq)

dq.popleft()
print(dq)

limit_dq = deque(maxlen=3)

for i in range(5):
    limit_dq.append(i)
    print(limit_dq)
'''
'''
Counter计数器
快速统计对象出现的次数


'''
from collections import Counter
words = ['apple', 'banana', 'orange', 'apple', 'banana', 'apple']


word_counts = Counter(words)


text = "hello world hello python"
text2 = "hello world hello python hello world"

text_counts =Counter(text)
text2_counts = Counter(text2)

print(word_counts.most_common(1))
print(text_counts)
print(text2_counts)

c1 = Counter(text)
c2 = Counter(text2)
print(c1+c2)


from collections import OrderedDict

od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3
print(od)
od.move_to_end('b')
print(od)


from collections import defaultdict

dd = defaultdict(int)
dd['a'] += 1
print(dd['a'])
print(dd['b'])
print(dd)