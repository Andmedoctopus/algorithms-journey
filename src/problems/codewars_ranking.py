avaiable_ranks = [i for i in range(-8, 9) if i != 0]


class CodewarUser:
    def __init__(self, rank=-8, progress=0):
        self.rank = rank
        self.progress = progress

    def set_next_rank(self):
        if self.rank == 8:
            return

        index = avaiable_ranks.index(self.rank)
        self.rank = avaiable_ranks[index + 1]

    def add_progress(self, value):
        print("calculation", self.progress, value)
        result = self.progress + value
        print(f"{result=} {self.rank=}")
        if result >= 100:
            self.set_next_rank()
            print(f"{result=} {self.rank=} {self.progress=}")
            self.progress = result - 100
            print(f"{result=} {self.rank=} {self.progress=}")
            print("<<<")
        else:
            self.progress = result

        if self.rank == 8:
            self.progress = 0

    def inc_progress(self, task_rank):
        diff = avaiable_ranks.index(task_rank) - avaiable_ranks.index(self.rank)
        print(f"before: {self.rank=}, {self.progress=}, {task_rank=} {diff=}")
        if diff == 0:
            self.add_progress(3)
        if diff == -1:
            self.add_progress(1)
        if diff <= -2:
            self.add_progress(0)
        if diff >= 1:
            earned = 10 * diff * diff
            rest = earned % 100
            print(f"complex: {earned=}, {rest=}, {self.progress=}")
            self.add_progress(rest)
            print(f"only rest: {self.progress=}")
            for _ in range(earned // 100):
                self.add_progress(100)
                print(f"increase: {self.progress=}")
        print(f"after: {self.rank=}, {self.progress=}, {task_rank=} {diff=}")
