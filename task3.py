import heapq


def min_cost_to_connect_cables(cables):
    heapq.heapify(cables)

    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        heapq.heappush(cables, cost)

    return total_cost


cables = [4, 3, 2, 6]

result = min_cost_to_connect_cables(cables)

print("Мінімальні витрати:", result)


print(min_cost_to_connect_cables([4, 3, 2, 6]))
print(min_cost_to_connect_cables([1, 2, 3, 4, 5]))
print(min_cost_to_connect_cables([10, 20, 30]))