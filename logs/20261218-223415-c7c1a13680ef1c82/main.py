import heapq
import ast

def min_interval(intervals, queries):
  intervals.sort()
  order = sorted(range(len(queries)), key = lambda i: queries[i])
  res = [-1] * len(queries)
  heap = []
  j = 0
  for i in order:
    q = queries[i]
    while j < len(intervals) and intervals[j][0] <= q:
      l, r = intervals[j]
      heapq.heappush(heap, (r - l + 1, r))
      j += 1
    while heap and heap[0][1] < q:
      heapq.heappop(heap)
    if heap:
      res[i] = heap[0][0]
  return res

intervals = ast.literal_eval(input())
queries = ast.literal_eval(input())
print(min_interval(intervals, queries))
              