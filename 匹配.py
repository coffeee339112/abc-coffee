print('流浪啡枝匹配系统')
print('请按照要求输入想要寻找的啡和枝的信息')
print('')
print('你需要依次评价这个啡枝的智商高低，香臭程度和勤劳程度，然后系统会自动给你匹配')
print('打分的区间是1-10 (ps:评判标准是越聪明或香或勤劳分越高)')
print('')
print('如果理解了请扣1')
understand = int(input(''))
print('')
if understand == 1:
    print('制作不易，求赏！(ps:可以夸夸啡)')

elif understand > 1:
    print('你好笨啊，是个臭枝在咨询吧，快回去再看一遍吧')

print('')

clever = int(input('你要寻找的啡枝的智商是：'))


if clever < 4:
    print('有点笨笨……')
elif clever < 8:
    print('那有一点点聪明')
elif clever <= 10:
    print('nia!!!!聪明绝顶！是啡的特征！')
print('')
smell = int(input('这个啡枝闻起来怎么样：'))

if smell < 3:
    print('怎么会如此臭臭...yue..')
elif smell < 6:
    print('臭是臭了点…但是还能接受´Д｀')
elif smell < 8:
    print('那还是有一点点香香哒！')
elif smell <= 10:
    print('我的天啊如此之香香！简直媲美啡窝!')
print('')
diligence = int(input('这个啡枝是勤劳的啡枝吗?'))

if diligence < 2:
    print('我的天啊如此懒懒，你确定要找的不是一坨便吗……')
elif diligence < 9:
    print('那也还好，挺勤快的')
elif diligence <= 10:
    print('好勤快好勤快！！！基本可以认定是啡啡啦！！！')
print('')
print('现在基本的数据都采集完了！')
print('数据整合中……')
print('数据分析中……')
print('')

print('数据解析完成！这边给到的匹配结果是：')

sum = clever + smell + diligence
if sum < 5:
    print('yueyueyue……好笨好笨……就是大便！真是一个雷霆大爆塞雷')
elif sum < 10:
    print('枝枝枝枝嗯嗯啊嗯嗯嗯嗯嗯嗯嗯啊啊啊啊如骚肛般笨笨臭')
elif sum < 15:
    print('这是一只没有很香香也没有很聪明更不勤劳的臭懒笨枝……和便几乎没有区别！')
elif sum < 20:
    print('这是一只普通的流浪啡！可以在示好后抱走！')
elif sum < 25 and smell > 5:
    print('这是一只色香味俱全的极品好啡！香喷喷香喷喷！嘟噜嘟噜嘟噜兹溜笃儿苏儿！！！')
else:
    print('是只温顺乖巧的好啡!')

print('')
print('匹配结果已出炉，欢迎再来匹配！')


