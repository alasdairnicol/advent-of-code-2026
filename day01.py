import math
from collections import Counter
lines = open("day01.txt").readlines()

c = Counter(int(x) for x in lines)
print(math.prod(x for x,y in c.most_common(3)))
print(math.prod(x for x,y in c.most_common()[-3:]))

