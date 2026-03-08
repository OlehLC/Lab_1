import random

class GeneticKnapsack:
    def __init__(self, items, capacity, pop_size=50, mut_rate=0.01, gens=100):
        self.items = items
        self.capacity = capacity
        self.pop_size = pop_size
        self.mut_rate = mut_rate
        self.gens = gens
        self.pop = [[random.randint(0, 1) for _ in range(len(items))] for _ in range(pop_size)]

    def _fitness(self, chromo):
        w = sum(self.items[i]['w'] for i in range(len(chromo)) if chromo[i])
        v = sum(self.items[i]['v'] for i in range(len(chromo)) if chromo[i])
        return v if w <= self.capacity else 0

    def _select(self):
        fits = [self._fitness(c) + 1 for c in self.pop]
        return random.choices(self.pop, weights=fits, k=2)

    def _crossover(self, p1, p2):
        pt = random.randint(1, len(self.items)-1)
        return p1[:pt] + p2[pt:], p2[:pt] + p1[pt:]

    def _mutate(self, chromo):
        for i in range(len(chromo)):
            if random.random() < self.mut_rate:
                chromo[i] = 1 - chromo[i]
        return chromo

    def run(self):
        for _ in range(self.gens):
            new_pop = []
            for _ in range(self.pop_size // 2):
                p1, p2 = self._select()
                c1, c2 = self._crossover(p1, p2)
                new_pop.extend([self._mutate(c1), self._mutate(c2)])
            self.pop = new_pop
        best = max(self.pop, key=self._fitness)
        return best, self._fitness(best)

if __name__ == "__main__":
    items = [{'w': 4, 'v': 10}, {'w': 2, 'v': 4}, {'w': 3, 'v': 7}, {'w': 1, 'v': 3}, {'w': 5, 'v': 12}]
    ga = GeneticKnapsack(items, capacity=8)
    res, val = ga.run()
    print(f"Result: {res}, Value: {val}")