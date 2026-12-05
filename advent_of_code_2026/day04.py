from collections import deque, Counter
from copy import deepcopy
from itertools import permutations, combinations, product # googled product

DAY = "04"


class AdventCode:

    # edge cases - just question mark (1), no permutation satisfies to just the length barcode, and short patterns
    @staticmethod
    def part1(inn: str):  # 2-3 hours way too long lots offuckups missed some edge cases
        codes = inn.split()
        codes = [x.strip() for x in codes]
        total_min = 0
        total = len(codes)
        total_check = 0
        #seen = set()
        # letters = ['r', 'g', 'b', 'o', 'v', 'y']
        
        for code in codes:  # all barcodes
            barcode = list(code)
            count = Counter(barcode)
            del count['?']

            if len(count) == 0:
                total_min += 1
                total_check +=1
                continue # edge case

            only_letters = list(count.keys()) # Only use letters in the barcode.

            if len(only_letters) == len(barcode):  # edge case fucking me up - assume unique char for each barcode (max 6 i guess)
                total_min += len(only_letters)
                total_check += 1
                continue
            for x in range(len(only_letters), len(barcode)):  # from # of letters to 8
                perms = list(product(only_letters, repeat=x)) # product permutation == can add more
                for perm in perms:  # all combos
                    # if perm in seen:
                    #     continue  # skip already used instruction.
                    passed = True
                    pattern = deque(perm*-(-len(barcode) // x)) # I googled the 2 negatives to ceiling part
                    queue = deque(deepcopy(barcode))
                    while queue:
                        letter = queue.popleft()
                        pat_let = pattern.popleft()
                        if letter in [pat_let, '?']:
                            continue
                        else:  # mismatch
                            passed = False
                            break
                    if passed:
                        break
                if passed:
                    total_min += x
                    total_check +=1
                    break
            if passed is False:  # means we never got a value for this barcode so its probably its max length
                total_min += len(code)
                total_check += 1


        assert total
        assert total_check # total and total_check are just for making sure i hit all points and all edge cases not skipping any.
        return total_min

    @staticmethod
    def part2(inn: str):  # 42 minutes much cleaner using indices
        codes = [x.strip() for x in inn.split()]
        mcode = ''
        for code in codes:
            mcode = mcode + code
        barcode = list(mcode)
        count = Counter(barcode)
        del count['?']

        only_letters = list(count.keys()) # Only use letters in the barcode.
        lets = {}
        for let in only_letters:
            lets[let] = barcode.index(let)
            # find case where index * letter number pattern == '?' or letter
        sorted(lets)
        bound = len(barcode)
        for x in range(len(only_letters), bound):  # from # of letters to 
            passed_initial_test = True
            for let, index in lets.items():
                while index+x < len(barcode):
                    if barcode[index+x] not in [let, '?']:
                        passed_initial_test = False
                        break
                    index = index + x
                if not passed_initial_test:
                    break  # can't be x # of sequence if one is misaligned. next 

            
            if passed_initial_test:  # done! This is it.
                return x
        return None # should never be here :)

            # the first occurrence of each letters index is stored, we should multiply pattern of length x starting with closest sorted index
            # rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r
            # start with guaranteed first letters that matter, then check indices if pattern go brr







            # perms = list(product(only_letters, repeat=x)) # product permutation == can add more
        #     for perm in perms:  # all combos
        #         passed = True
        #         pattern = deque(perm*-(-len(barcode) // x)) # I googled the 2 negatives to ceiling part
        #         queue = deque(deepcopy(barcode))
        #         while queue:
        #             letter = queue.popleft()
        #             pat_let = pattern.popleft()
        #             if letter in [pat_let, '?']:
        #                 continue
        #             else:  # mismatch
        #                 passed = False
        #                 break
        #         if passed:
        #             break
        #     if passed:
        #         total_min += x
        #         total_check +=1
        #         break
        # if passed is False:  # means we never got a value for this barcode so its probably its max length
        #     total_min += len(code)
        #     total_check += 1

        return x
