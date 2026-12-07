class Recursion:

    # store lists as class variables
    numbers = [ 9, 4, 8, 10, 2, 4, 8, 3, 14, 4, 8]

    numb_2 = [  8, 10, 2, 14, 4]

    numb_3 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246
    ]
    numb_4 = [  260, 720, 225, 179, 101, 767, 167, 200, 157, 289,
                318, 303, 153, 290, 201, 594, 457, 607, 592, 246,
                132, 135, 584, 432, 591, 204, 417, 405, 362, 658,
                136, 751, 583, 536, 293, 493, 431, 780, 563, 703,
                400, 618, 397, 320, 513, 708, 319, 317, 685, 347,
                758, 439, 145, 378, 158, 384, 551, 110, 408, 648,
                847, 498,  50,  19,     # 64 numbers
    ]


    def __init__(self):
        """
        Constructor.
        """

    def sum(self, _numbers) -> int:
        if len(_numbers) == 0:
            return 0

        first = _numbers[0]
        remaining = _numbers[1:]

        return first + self.sum(remaining)

    def fib(self, _n) -> int:
        """
        Return value of n-th Fibonacci number.
        """
        if _n == 0:
            return 0
        if _n == 1:
            return 1

        return self.fib(_n - 1) + self.fib(_n - 2)


    def fib_memo(self, _n, memo=None) -> int:
        if _n == 0:
            return 0
        if _n == 1:
            return 1

        if memo is None:
            memo = {}

        if _n in memo:
            return memo[_n]

        memo[_n] = self.fib_memo(_n - 1, memo) + self.fib_memo(_n - 2, memo)

        return memo[_n]


    def fib_gen(self, _n):
        """
        Return a generator object that yields two lists:
        one with n and the other with corresponding fib(n).
        """
        numbers = list(range(_n + 1))
        fibonacci = [self.fib(i) for i in numbers]

        yield (numbers, fibonacci)




    def perm(self, _numbers) -> list:
        res = []

        # Base case: empty list
        if len(_numbers) == 0:
            return [[]]

        # Try each number as the first element
        for i in range(len(_numbers)):
            first = _numbers[i]
            remaining = _numbers[:i] + _numbers[i+1:]

            # Recursively find permutations of remaining numbers
            sub_permutations = self.perm(remaining)

            # Add first number to each result
            for p in sub_permutations:
                res.append([first] + p)

        return res




    def pset(self, _numbers) -> list:
        res = []

        # Base case: empty list
        if len(_numbers) == 0:
            return [[]]

        # Remove the first number
        first = _numbers[0]
        remaining = _numbers[1:]

        # Find subsets of the remaining numbers
        sub_sets = self.pset(remaining)

        # Keep existing subsets
        res = sub_sets.copy()

        # Add the first number to each subset
        for subset in sub_sets:
            res.append([first] + subset)

        return res


    def find(self, _numbers, match_func) -> list:
        res = []

        for number in _numbers:
            if match_func(number):
                res.append(number)

        return res


    def find_adjacent(self, pair, _numbers) -> list:
        res = []

        for i in range(len(_numbers) - 1):
            if _numbers[i] == pair[0] and _numbers[i + 1] == pair[1]:
                res.append(i)

        return res


    def find_pairs(self, n, _numbers) -> list:
        res = []

        for i in range(len(_numbers)):
            for j in range(i + 1, len(_numbers)):
                if _numbers[i] + _numbers[j] == n:
                    pair = sorted([_numbers[i], _numbers[j]])

                    if pair not in res:
                        res.append(pair)

        return res

 
    # def find_all_sums(self, n, _numbers) -> list:
    #     res = []

    #     # Generate all possible subsets
    #     combinations = self.pset(_numbers)

    #     # Keep only subsets whose sum equals n
    #     for combination in combinations:
    #         if sum(combination) == n:
    #             res.append(combination)

    #     return res





    def find_all_sums(self, n, _numbers) -> list:
        if n <= 0:
            return []
        res = []

        current = []

        def search(index, total):
            if total == n:
                res.append(current.copy())
                return

            if total > n or index == len(_numbers):
                return

            # Include the current number
            current.append(_numbers[index])
            search(index + 1, total + _numbers[index])

            # Backtrack
            current.pop()

            # Skip the current number
            search(index + 1, total)

        search(0, 0)

        res.sort(key=lambda x: (len(x), x[0]))

        return res
