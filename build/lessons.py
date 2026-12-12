# example, invariant, test arguments and expected result, reference implementation
lessons={
1:("Swap the ends of [4,7,9,2] to get [2,7,9,4]. Swap the middle pair to finish.","Everything outside the two pointers is already in its final position. Stop when they meet to leave an odd middle element untouched.",[(([4,7,9,2],),[2,9,7,4]),(([],),[]),(([1],),[1])],"""def solve(a):
    left, right = 0, len(a)-1
    while left < right:
        a[left], a[right] = a[right], a[left]
        left += 1
        right -= 1
    return a"""),
3:("In [8,8,5,9], the second 8 changes nothing. Reading 9 moves the old maximum 8 into second place.","Keep two distinct values. Use None for a missing rank so negative inputs work. Return None if there is no runner-up.",[(([8,8,5,9],),8),(([-5,-2],),-5),(([4,4],),None)],"""def solve(a):
    first = second = None
    for x in a:
        if first is None or x > first:
            first, second = x, first
        elif x != first and (second is None or x > second):
            second = x
    return second"""),
8:("Find 8 in [1,4,6,8,9]. Midpoint 6 rules out indices 0 through 2. The next midpoint gives index 3.","Use a closed interval. Every failed comparison removes the midpoint too. Return any matching index or −1.",[(([1,4,6,8,9],8),3),(([],4),-1),(([0],0),0)],"""def solve(a, target):
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid+1
        else:
            hi = mid-1
    return -1"""),
25:("In [7,2,7], regroup the XOR as (7 XOR 7) XOR 2. The pair cancels.","Each repeated number occurs exactly twice. XOR is associative and commutative, so order cannot change the result.",[(([7,2,7],),2),(([-1],),-1)],"""def solve(a):
    result = 0
    for x in a:
        result ^= x
    return result"""),
28:("For [−2,3,−1,4] the best sums ending at each position are −2,3,2,6. The answer uses the final three values.","A subarray ending here either starts here or extends the previous best ending. Seed from the first value because the chosen subarray must be nonempty.",[(([-2,3,-1,4],),6),(([-6,-3],),-3)],"""def solve(a):
    ending = best = a[0]
    for i in range(1, len(a)):
        ending = max(a[i], ending+a[i])
        best = max(best, ending)
    return best"""),
36:("In abba, the second b moves the left boundary to index 2. The final a cannot move it back. The answer is 2.","Store the most recent position of each character. The live window must start after any matching character still inside it.",[(('abba',),2),(('',),0),(('abcabc',),3)],"""def solve(s):
    last = {}
    left = best = 0
    for right, c in enumerate(s):
        left = max(left, last.get(c, -1)+1)
        last[c] = right
        best = max(best, right-left+1)
    return best"""),
42:("With coins [1,2] and amount 4, choose zero, one or two 2s. These three combinations exhaust the choices.","Use distinct positive denominations. Processing coins outside the amount loop fixes their order so permutations count once. Ascending amounts allow reuse.",[(([1,2],4),3),(([2],3),0),(([],0),1)],"""def solve(coins, amount):
    ways = [1] + [0]*amount
    for coin in coins:
        for i in range(coin, amount+1):
            ways[i] += ways[i-coin]
    return ways[amount]"""),
43:("With pairs [1,0] and [2,1], take course 0, then 1, then 2. Adding [0,2] leaves no possible first course.","A pair [course, required] points from required to course. Each queued vertex has no unmet dependencies. If some vertices remain, a cycle blocks them.",[((3,[[1,0],[2,1]]),True),((2,[[0,1],[1,0]]),False)],"""from collections import deque

def solve(n, pairs):
    edges = [[] for _ in range(n)]
    degree = [0]*n
    for course, required in pairs:
        edges[required].append(course)
        degree[course] += 1
    ready = deque(i for i in range(n) if not degree[i])
    count = 0
    while ready:
        u = ready.popleft()
        count += 1
        for v in edges[u]:
            degree[v] -= 1
            if degree[v] == 0:
                ready.append(v)
    return count == n"""),
66:("For [1,3,4] and target 6, taking 4 first needs two more coins. Two 3s are better.","Try each positive denomination as the last coin. A reachable amount of x never needs more than x coins. Use target+1 as infinity.",[(([1,3,4],6),2),(([2],3),-1),(([1],0),0)],"""def solve(coins, target):
    dp = [0] + [target+1]*target
    for x in range(1, target+1):
        for c in coins:
            if c <= x:
                dp[x] = min(dp[x], dp[x-c]+1)
    return dp[target] if dp[target] <= target else -1"""),
70:("For [3,5,2,4,6], the tails change from [3,5] to [2,5], [2,4], then [2,4,6].","Keep the smallest possible last value at every length. Replacing the first tail ≥ x prevents duplicate values from extending a strict sequence. The tails themselves need not form the answer sequence.",[(([3,5,2,4,6],),3),(([2,2],),1),(([],),0)],"""from bisect import bisect_left

def solve(a):
    tails = []
    for x in a:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)"""),
84:("For [7,2,5,10,8] and two parts, cap 17 forces [7,2,5], [10], [8]. Cap 18 allows [7,2,5], [10,8].","Require nonnegative values and 1 ≤ k ≤ n. Greedily fill each part as far as possible. Raising the cap cannot increase the minimum part count. Spare splits can always reach exactly k.",[(([7,2,5,10,8],2),18),(([0,0],2),0),(([9,1],1),10)],"""def solve(a, k):
    low, high = max(a), sum(a)
    while low < high:
        cap = (low+high)//2
        parts, total = 1, 0
        for x in a:
            if total+x > cap:
                parts += 1
                total = 0
            total += x
        if parts <= k:
            high = cap
        else:
            low = cap+1
    return low"""),
86:("Jobs (1,3,5), (2,5,8), (3,6,6) allow the first and third to touch at time 3. Together they earn 11.","Sort by finish time. For each job either skip it or add its profit to the best prefix ending by its start. Binary search counts the compatible prefix.",[(([(1,3,5),(2,5,8),(3,6,6)],),11),(([],),0)],"""from bisect import bisect_right

def solve(jobs):
    ends, dp = [], [0]
    for start, end, profit in sorted(jobs, key=lambda j: j[1]):
        j = bisect_right(ends, start)
        dp.append(max(dp[-1], dp[j]+profit))
        ends.append(end)
    return dp[-1]"""),
104:("For [4,2,5,1] with width 2, the maxima are 4,5,5. On inserting 5, remove 2 because 5 is newer and larger.","Store indices in decreasing order of value. Expire old indices at the front. Each index enters and leaves at most once. Require 1 ≤ k ≤ n.",[(([4,2,5,1],2),[4,5,5]),(([2,2],1),[2,2])],"""from collections import deque

def solve(a, k):
    q, result = deque(), []
    for i, x in enumerate(a):
        while q and q[0] <= i-k:
            q.popleft()
        while q and a[q[-1]] <= x:
            q.pop()
        q.append(i)
        if i >= k-1:
            result.append(a[q[0]])
    return result"""),
105:("In [[0,1],[1,0]], either route crosses one obstacle. A budget of one gives distance two. Zero makes the goal unreachable.","Start and finish on empty cells. Move in four directions. BFS visits shorter paths first. Prune arrivals with no more remaining budget than a previous visit to that cell.",[(([[0,1],[1,0]],1),2),(([[0,1],[1,0]],0),-1),(([[0]],0),0)],"""from collections import deque

def solve(grid, k):
    m, n = len(grid), len(grid[0])
    best = {(0,0): k}
    q = deque([(0,0,k,0)])
    while q:
        r,c,left,d = q.popleft()
        if (r,c) == (m-1,n-1):
            return d
        for x,y in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
            if 0 <= x < m and 0 <= y < n:
                budget = left-grid[x][y]
                if budget > best.get((x,y), -1):
                    best[x,y] = budget
                    q.append((x,y,budget,d+1))
    return -1""")}
