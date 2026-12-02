from collections import deque, Counter
from copy import deepcopy

DAY = "01"


class AdventCode:
    @staticmethod # took 10 minutes, no google needed saw most_common in Counter. code.
    def part1(inn: str):
        # q: identify the three most common IDs in the list then x3
        # edge cases: == total counts across board, lets just assume 3 unique highest values.
        inn = [int(x.strip()) for x in inn.split()]
        lazy_way = Counter(inn).most_common(3) # saw this while looking at Counter code
        # lazy_way = sorted(lazy_way)
        count = 0
        product = 1
        for (x, y) in lazy_way: # we know Counter is OrderedDict so always out in order
            if count == 3:
                break
            count += 1
            product *= x
        return product





    @staticmethod
    def part2(inn: str):  # took 10 min, had to google the sorted lambda syntax
        # q: identify the three least common IDs in the list then x3
        inn = [int(x.strip()) for x in inn.split()]
        counts = Counter(inn)
        counts = sorted(counts.items(), key=lambda item: item[1])
        count = 0
        product = 1
        for (x, _) in counts:
            if count == 3:
                break
            count += 1
            product *= x
        return product
