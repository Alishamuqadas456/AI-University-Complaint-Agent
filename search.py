

import heapq
import itertools
from dataclasses import dataclass

MAX_EXACT = 12   


@dataclass
class SearchResult:
    order: list            
    cost: int              
    nodes_expanded: int   
    method: str            


def weighted_wait(order):
    
    clock = 0
    total = 0
    for item in order:
        total += item.priority * clock
        clock += item.service_time
    return total


def _greedy_order(complaints):
    
    return sorted(complaints, key=lambda c: c.priority / c.service_time,
                  reverse=True)


def astar_schedule(complaints):
   
    items = list(complaints)
    n = len(items)

    if n == 0:
        return SearchResult([], 0, 0, "A*")
    if n > MAX_EXACT:
        order = _greedy_order(items)
        return SearchResult(order, weighted_wait(order), 0,
                            "greedy (weight/time rule)")

    full_mask = (1 << n) - 1
    weights = [c.priority for c in items]
    times = [c.service_time for c in items]
    total_weight = sum(weights)

    counter = itertools.count()         
    heap = [(0, next(counter), 0, 0, 0, ())]
    best_g = {0: 0}
    expanded = 0

    while heap:
        f, _, g, clock, mask, path = heapq.heappop(heap)

        if g > best_g.get(mask, float("inf")):
            continue                      

        if mask == full_mask:
            order = [items[i] for i in path]
            return SearchResult(order, g, expanded, "A*")

        expanded += 1
        for i in range(n):
            if mask & (1 << i):
                continue
            new_g = g + weights[i] * clock
            new_clock = clock + times[i]
            new_mask = mask | (1 << i)
            if new_g >= best_g.get(new_mask, float("inf")):
                continue
            best_g[new_mask] = new_g

            remaining_weight = total_weight - sum(
                weights[k] for k in range(n) if new_mask & (1 << k)
            )
            h = remaining_weight * new_clock
            heapq.heappush(
                heap,
                (new_g + h, next(counter), new_g, new_clock, new_mask,
                 path + (i,)),
            )

   
    order = _greedy_order(items)
    return SearchResult(order, weighted_wait(order), expanded, "greedy fallback")
