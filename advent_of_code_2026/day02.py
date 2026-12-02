from collections import deque, Counter
from copy import deepcopy

DAY = "02"


class AdventCode:
    @staticmethod
    def part1(inn: str):  # 42 min including read of problem weird wording (also eric helped a lot)
        pattern = "roygbv"
        how_many_all_letters_program = Counter(list(inn))
        sum_how_many = sum(how_many_all_letters_program.values())
        pattern = pattern * (sum_how_many + 1)
        queue = deque(list(pattern))
        program = deque(list(inn))
        distance = 0
        # always starts ad red count distance for pattern
        pop_r = queue.popleft() # remove initial r
        while program:
            letter = program.popleft()
            while queue:
                current = queue.popleft()
                distance += 1
                if letter == current:
                    break
            if not queue:
                #. check whats wrong here
                pass
        return distance

    @staticmethod
    def part2(inn: str):  # 16 min to solve 21 including read. small variable swapbug because bad naming conventions
        pattern = "roygbv"
        how_many_all_letters_program = Counter(list(inn))

        # create optimal pattern first always starts R then -> v -> b -> g -> y -> o
        new_program = ""
        for let in ['r', 'v', 'b', 'g', 'y', 'o']:
            new_program = new_program + let*how_many_all_letters_program[let]


        sum_how_many = sum(how_many_all_letters_program.values())
        pattern = pattern * (sum_how_many + 1)
        queue = deque(list(pattern))
        program = deque(list(new_program))
        distance = 0
        # always starts ad red count distance for pattern
        pop_r = queue.popleft() # remove initial r
        while program:
            letter = program.popleft()
            while queue:
                current = queue.popleft()
                distance += 1
                if letter == current:
                    break
            if not queue:
                #. check whats wrong here
                pass
        return distance
