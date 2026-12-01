from collections import Counter
from math import prod

c = Counter(open("input01.txt"))
print("answer 1:", prod([int(k) for k, _ in c.most_common(3)]))
print("answer 2:", prod([int(k) for k, _ in c.most_common()[len(c)-3:]]))
