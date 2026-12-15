from itertools import *
k = 1
for i in product(sorted('ЦИТРУС'), repeat = 5):
    item = ''.join(i)
    print(k, item)
    k += 1
    if k == 10:
        break
    # if item.count('И') == 2 and 'ЦЦ' not in item:
    #     print(k, item)
    # k += 1