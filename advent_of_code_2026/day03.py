from collections import deque, Counter
from copy import deepcopy

DAY = "03"


class AdventCode:
    
    def part1(self, inn: str):  # 1 hr 17 min to do
        # create grid system, then find every '#' position
        # rules: just cuz one '#' is used doesnt mean it wont be used in another square
        # rule: suqares can overlap and be in each other
        # idea: find all squares by going diagonally and seeing if the proper places have '#' and in bound
        grid = inn.split()
        grid = [list(x) for x in grid]
        # find all # points and do check
        seen = set()
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '#':
                    square = self.check_diagonal(x, y, grid, seen)
                    if square and square not in seen:
                        seen.update(square)
        return len(seen)
            
        # start iterating through them and check if they have a matching diagonal

    def check_diagonal(self, x, y, grid, seen):
        """ if diagonal, check if square, if square true"""
        deltas = {'u': (0, -1), 'd': (0, 1), 'l': (-1, 0), 'r': (1, 0)}

        diagonals = {'dl': (-1, 1), 'dr': (1, 1),
                      'ul': (-1, -1), 'ur': (1, -1)}
        all_squares = set()
        # check all out of bounds eliminate those first
        for direction, (dx, dy) in diagonals.items():
            cx, cy = dx+x, dy+y
            # check in bounds
            if len(grid[0]) > cx >= 0 and len(grid) > cy >= 0:
                for distance in range(1, len(grid)-y):  # this line will fuckup investigate later
                    # its in bounds check if hashtag if so check other points of distance
                    if len(grid[0]) > cx >= 0 and len(grid) > cy >= 0 and grid[cy][cx] == '#':
                        square_pos = set()
                        square_pos.add((x,y))
                        square_pos.add((cx, cy))
                        # that means gotta have one UP x distance and one LEFT x distance (in my example)
                        # do inverse so we did dr
                        remaining = set(deltas.keys()) - set(list(direction))
                        # check the other 2 corners
                        for remain in remaining:
                            ddx, ddy = deltas[remain]
                            ddx, ddy = (ddx*distance) + cx, (ddy*distance) + cy
                            if len(grid[0]) > ddx >= 0 and len(grid) > ddy >= 0 and grid[ddy][ddx] == '#':
                                square_pos.add((ddx, ddy))
                        if len(square_pos) == 4:
                            all_squares.add(frozenset(square_pos))
                    cx, cy = dx+cx, dy+cy
        return all_squares

    def part2(self, inn: str):  # 52 min felt easier this way than p1way
        grid = inn.split()
        grid = [list(x) for x in grid]
        seen = set()
        hash_tags = set() # find all # points and do check
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '#':
                    hash_tags.add((x, y))
        queue = deque(deepcopy(hash_tags)) # for the boys
        while queue:
            cur_x, cur_y = queue.popleft()
            for x2, y2 in hash_tags:
                if x2==cur_x and cur_y==y2:
                    continue
                # assume this path pattern; do this pattern all directions, and continue down path until square
                dist_x, dist_y = x2-cur_x, y2-cur_y # (-1, 3)
                # find a given direction and check for 3 more of same path - i did on paper.
                deltas = [(dist_y, -1*dist_x), (-1*dist_x, -1*dist_y), (-1*dist_y, dist_x)]
                square = {(x2, y2)}
                posx, posy = x2, y2
                for mov_x, mov_y in deltas:  # order matters :)
                    posx, posy = posx + mov_x, posy + mov_y
                    if (posx, posy) not in hash_tags:  # neat no need to check bounds.
                        break
                    square.add((posx, posy))
                if len(square) == 4 and cur_x == posx and cur_y == posy:
                    seen.add(frozenset(square))
        return len(seen)
