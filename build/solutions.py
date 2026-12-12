"""Executable examples use plain lists and strings so that students can run them in a browser."""
from lessons import lessons
def add(i,args,why,cases,body,helper=''):
    assert i not in lessons
    code=helper+'def solve('+args+'):\n'+'\n'.join('    '+line for line in body.splitlines())
    lessons[i]=('',why,cases,code)
def single(*cases):return [((arg,),out) for arg,out in cases]
add(2,'s','Move only the pointer that sees punctuation. Once both characters are valid, a mismatch cannot be repaired by any inner pair.',single(('Madam!',True),('a,b',False),('',True)),'''i, j = 0, len(s)-1
while i < j:
    if not s[i].isalnum():
        i += 1
    elif not s[j].isalnum():
        j -= 1
    else:
        if s[i].lower() != s[j].lower():
            return False
        i += 1
        j -= 1
return True''')
add(4,'s','Count English letters only. Counting every non-vowel as a consonant would count digits too. Return the two totals as a list.',single(('Hi!',[1,1]),('AGE 24',[2,1]),('',[0,0])),'''v = c = 0
for ch in s:
    if ch.isascii() and ch.isalpha():
        if ch.lower() in 'aeiou':
            v += 1
        else:
            c += 1
return [v, c]''')
for i in (5,33):
 add(i,'a','Adding zero changes no sum. Choose the upper limit carefully. Here the missing value can be '+('zero or n.' if i==5 else 'as large as the array length plus one.'),single(([3,0,1],2),([],0),([0,1],2)) if i==5 else single(([1,2,4],3),([],1),([2],1)),f'''n = len(a){"" if i==5 else " + 1"}
return n*(n+1)//2 - sum(a)''')
add(6,'n','Every composite has a divisor at most its square root. A strict less-than test misses squares like 49.',single((2,True),(49,False),(1,False),(97,True)),'''d = 2
while d*d <= n:
    if n % d == 0:
        return False
    d += 1
return n >= 2''')
add(7,'n','Return the terms as a list for testing. The two working variables always hold consecutive terms. In a printing version emit each value instead of storing it.',single((5,[0,1,1,2,3]),(0,[]),(1,[0])),'''a, b = 0, 1
out = []
for _ in range(n):
    out.append(a)
    a, b = b, a+b
return out''')
chain='''class Node:
    def __init__(self, val, nxt=None):
        self.val, self.next = val, nxt

def chain(a):
    head = None
    for x in reversed(a):
        head = Node(x, head)
    return head

def values(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

'''
reverse='''def reverse(head):
    prev = None
    while head:
        nxt = head.next
        head.next = prev
        prev, head = head, nxt
    return prev

'''
add(9,'a','The adapter builds nodes from the list. Save the unreversed suffix before redirecting a pointer. Only the reversed prefix and the remaining suffix matter.',single(([2,5,7],[7,5,2]),([],[]),([4],[4])),'return values(reverse(chain(a)))',chain+reverse)
add(10,'a, b','For lowercase English strings the counter has at most 26 entries. Count equality enforces both length and multiplicities.',[(('eat','tea'),True),(('aa','a'),False),(('',''),True)],'''from collections import Counter
return Counter(a) == Counter(b)''')
add(11,'a','Map each absolute value v to slot v−1. Its sign records the first visit. Emit duplicates in order of their second appearance.',single(([4,3,2,7,8,2,3,1],[2,3]),([1,1],[1]),([1],[])),'''out = []
for x in a:
    i = abs(x)-1
    if a[i] < 0:
        out.append(i+1)
    else:
        a[i] = -a[i]
return out''')
add(12,'a, k','Reverse the whole sequence to bring the final block to the front. Reverse each block to restore internal order. Handle empty input before taking a remainder.',[(([1,2,3,4,5],7),[4,5,1,2,3]),(([],2),[]),(([1,2],0),[1,2])],'''def flip(i, j):
    while i < j:
        a[i], a[j] = a[j], a[i]
        i += 1
        j -= 1
if a:
    k %= len(a)
    flip(0, len(a)-1)
    flip(0, k-1)
    flip(k, len(a)-1)
return a''')
add(13,'a','Both diagonals visit one cell per row. Test column equality to skip the one possible overlap.',single(([[1,2],[3,4]],10),([[7]],7),([],0)),'''total = 0
for i, row in enumerate(a):
    j = len(a)-1-i
    total += row[i]
    if i != j:
        total += row[j]
return total''')
add(14,'a','After a pass the largest remaining value is fixed at the right. A pass with no swap proves that every adjacent pair is ordered.',single(([4,1,3],[1,3,4]),([2,2],[2,2]),([],[])),'''for end in range(len(a)-1, 0, -1):
    changed = False
    for i in range(end):
        if a[i] > a[i+1]:
            a[i], a[i+1] = a[i+1], a[i]
            changed = True
    if not changed:
        break
return a''')
add(15,'n','Subtracting one flips the lowest set bit and all bits below it. AND removes exactly that bit. Exclude zero explicitly.',single((1,True),(0,False),(12,False),(16,True)),'return n > 0 and (n & (n-1)) == 0')
add(16,'a, b','Remove a value on its first match. This preserves order of first appearance in b and prevents repeat output.',[(([2,1,2],[2,2,1]),[2,1]),(([],[1]),[])],'''left = set(a)
out = []
for x in b:
    if x in left:
        out.append(x)
        left.remove(x)
return out''')
add(17,'a','An element adds a new set entry only on its first occurrence. Losing even one entry proves repetition.',single(([1,2,1],True),([1,2],False),([],False)),'return len(set(a)) != len(a)')
add(18,'a','All values are positive, so extending a strict increasing run always helps. Reset on equality or descent.',single(([3,4,2,9],11),([5,5],5),([],0)),'''best = total = 0
for i,x in enumerate(a):
    total = total+x if i and a[i-1] < x else x
    best = max(best, total)
return best''')
add(19,'s','Skip trailing spaces and remember the last non-space position. The difference in indices is the length without a temporary split.',single(('go home  ',4),('  ',0),('x',1)),'''i = len(s)-1
while i >= 0 and s[i] == ' ':
    i -= 1
end = i
while i >= 0 and s[i] != ' ':
    i -= 1
return end-i''')
for i in (20,22):
 add(i,'n','For nonnegative n, search for the largest integer with square at most n. At exit lo is the first value too large, so hi is the floor root.',single((81,True),(82,False),(0,True)) if i==20 else single((15,3),(16,4),(0,0)),'''lo, hi = 0, n
while lo <= hi:
    mid = (lo+hi)//2
    if mid*mid <= n:
        lo = mid+1
    else:
        hi = mid-1
return '''+('hi*hi == n' if i==20 else 'hi'))
add(21,'a, m, b','Array a has m valid entries followed by len(b) spare slots. Writing at the end prevents overwriting unread values.',[(([1,4,0,0],2,[2,5]),[1,2,4,5]),(([0],0,[3]),[3]),(([2],1,[]),[2])],'''i, j = m-1, len(b)-1
while j >= 0:
    if i >= 0 and a[i] > b[j]:
        a[i+j+1] = a[i]
        i -= 1
    else:
        a[i+j+1] = b[j]
        j -= 1
return a''')
add(23,'a','Cancel pairs of different values. An element with more than half the votes survives. Without that promise, verify its count in a second pass.',single(([2,1,2],2),([4],4),([-1,0,-1],-1)),'''balance = 0
for x in a:
    if balance == 0:
        candidate = x
    balance += 1 if x == candidate else -1
return candidate''')
add(24,'n','The last step came from n−1 or n−2. There is one way to stand still at zero, which seeds the recurrence.',single((0,1),(1,1),(4,5)),'''a, b = 1, 1
for _ in range(n):
    a, b = b, a+b
return a''')
add(26,'n','Pad the previous row with zero on opposite ends. Corresponding sums give the next row, including both boundary ones.',single((3,[[1],[1,1],[1,2,1]]),(0,[])),'''out = []
row = [1]
for _ in range(n):
    out.append(row)
    row = [x+y for x,y in zip([0]+row, row+[0])]
return out''')
add(27,'a','The written prefix contains one copy of every value seen. Only compare with the last value written because the input is sorted. Return the prefix length.',single(([1,1,2,2,3],3),([],0),([5,5],1)),'''k = 0
for x in a:
    if k == 0 or a[k-1] != x:
        a[k] = x
        k += 1
return k''')
tree='''from collections import deque

class Node:
    def __init__(self, v):
        self.v = v
        self.left = self.right = None

def tree(a):
    if not a or a[0] is None:
        return None
    root = Node(a[0])
    q, it = deque([root]), iter(a[1:])
    while q:
        node = q.popleft()
        for side in ('left','right'):
            v = next(it, None)
            if v is not None:
                child = Node(v)
                setattr(node, side, child)
                q.append(child)
    return root

'''
add(29,'a','Mirror pairs must both be absent or have equal values. Cross the left and right children at every recursive call.',single(([1,2,2,None,3,3],True),([1,2,2,None,3,None,3],False),([],True)),'''def mirror(x, y):
    if not x or not y:
        return x is y
    return (x.v == y.v and mirror(x.left,y.right)
            and mirror(x.right,y.left))
root = tree(a)
return mirror(root, root)''',tree)
add(30,'a','The height in nodes is one plus the taller subtree. An empty child contributes zero. Use an explicit stack for very deep trees.',single(([],0),([3,9,20,None,None,15,7],3),([1],1)),'''def depth(x):
    if not x:
        return 0
    return 1+max(depth(x.left), depth(x.right))
return depth(tree(a))''',tree)
add(31,'a','At a possible selling day the cheapest earlier price dominates all other buys. Starting at zero allows no trade.',single(([7,1,5,3,6,4],5),([5,3,1],0),([],0)),'''low, profit = float('inf'), 0
for price in a:
    low = min(low, price)
    profit = max(profit, price-low)
return profit''')
add(32,'a','Compact nonzero items in the order seen. The write index never passes the read index. Fill the remaining slots with zero.',single(([0,1,0,3,12],[1,3,12,0,0]),([0,0],[0,0]),([],[])),'''i = 0
for x in a:
    if x:
        a[i] = x
        i += 1
for j in range(i, len(a)):
    a[j] = 0
return a''')
add(34,'s','Push opening brackets. A close must match the last still-open bracket. At the end a nonempty stack means unfinished pairs.',single(('([])',True),('([)]',False),('(',False),('',True)),'''stack = []
pair = {')':'(', ']':'[', '}':'{'}
for c in s:
    if c in pair:
        if not stack or stack.pop() != pair[c]:
            return False
    else:
        stack.append(c)
return not stack''')
add(35,'a, pos','Connect the tail to the zero-based index pos, or use −1 for no cycle. On a loop the faster pointer gains one node per step and eventually catches the slower pointer.',[(([1,2,3],1),True),(([1,1],-1),False),(([1],0),True)],'''head = chain(a)
if pos >= 0:
    tail = target = head
    for _ in range(pos):
        target = target.next
    while tail.next:
        tail = tail.next
    tail.next = target
slow = fast = head
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
    if slow is fast:
        return True
return False''',chain)
add(37,'a','The longest nonincreasing suffix is already maximal. Raise its preceding pivot by the smallest possible amount, then make the suffix minimal.',single(([1,3,2],[2,1,3]),([3,2,1],[1,2,3]),([1,5,1],[5,1,1])),'''i = len(a)-2
while i >= 0 and a[i] >= a[i+1]:
    i -= 1
j = len(a)-1
if i >= 0:
    while a[j] <= a[i]:
        j -= 1
    a[i], a[j] = a[j], a[i]
i, j = i+1, len(a)-1
while i < j:
    a[i], a[j] = a[j], a[i]
    i += 1
    j -= 1
return a''')
add(38,'a','A negative factor reverses product order. Retain both extremes before applying the next factor. Allow a new nonempty interval at every position.',single(([-2,3,-4],24),([-1,0,-2],0),([-3],-3)),'''low = high = best = a[0]
for i in range(1,len(a)):
    x = a[i]
    vals = (x, x*low, x*high)
    low, high = min(vals), max(vals)
    best = max(best, high)
return best''')
add(39,'a','A shorter wall limits the water level. Keeping it and moving the taller wall can only reduce width, so discard the shorter one.',single(([1,8,6,2,5,4,8,3,7],49),([1,1],1)),'''i, j, best = 0, len(a)-1, 0
while i < j:
    best = max(best, (j-i)*min(a[i], a[j]))
    if a[i] < a[j]:
        i += 1
    else:
        j -= 1
return best''')
add(40,'a','Fix a first value in sorted order. If the sum is too small advance the lower end. Skip repeated first and second values for unique, sorted triples.',single(([-1,0,1,2,-1,-4],[[-1,-1,2],[-1,0,1]]),([0,0,0,0],[[0,0,0]]),([1,2],[])),'''a.sort()
out = []
for i,x in enumerate(a):
    if i and a[i-1] == x:
        continue
    l, r = i+1, len(a)-1
    while l < r:
        s = x+a[l]+a[r]
        if s > 0:
            r -= 1
        elif s < 0:
            l += 1
        else:
            out.append([x,a[l],a[r]])
            l += 1
            r -= 1
            while l < r and a[l] == a[l-1]:
                l += 1
return out''')
add(41,'board, word','Pass rows as strings. Mark cells on this path only. Removing a cell on return lets another start use it.',[((['AB','CD'],'ABD'),True),((['AB','CD'],'ABA'),False),(([],'A'),False)],'''path = set()
def walk(i,j,k):
    if k == len(word):
        return True
    if not (0 <= i < len(board) and 0 <= j < len(board[i])):
        return False
    if (i,j) in path or board[i][j] != word[k]:
        return False
    path.add((i,j))
    ok = any(walk(x,y,k+1) for x,y in
             [(i+1,j),(i-1,j),(i,j+1),(i,j-1)])
    path.remove((i,j))
    return ok
return any(walk(i,j,0) for i,row in enumerate(board)
           for j in range(len(row)))''')
add(44,'a','An uphill step guarantees some peak to the right, possibly at the boundary. For reproducibility take the lower midpoint and follow that slope.',single(([1,4,2,3],1),([1],0),([1,2,3],2)),'''l, r = 0, len(a)-1
while l < r:
    mid = (l+r)//2
    if a[mid] < a[mid+1]:
        l = mid+1
    else:
        r = mid
return l''')
add(45,'a','Taking a house forces you to skip its predecessor. Compare that option with the best total through the previous house.',single(([2,7,9,3,1],12),([],0),([9,1,1,9],18)),'''older = last = 0
for x in a:
    older, last = last, max(last, older+x)
return last''')
add(46,'a','Maintain zeros before lo and twos after hi. A value swapped from the right is unclassified, so revisit the current index.',single(([2,0,2,1,1,0],[0,0,1,1,2,2]),([2,1,0],[0,1,2]),([],[])),'''lo = i = 0
hi = len(a)-1
while i <= hi:
    if a[i] == 2:
        a[i], a[hi] = a[hi], a[i]
        hi -= 1
    else:
        if a[i] == 0:
            a[i], a[lo] = a[lo], a[i]
            lo += 1
        i += 1
return a''')
add(47,'a, k','Keep the k highest frequencies in a min-heap. Use decreasing frequency and then smaller value first for output.',[(([3,1,3,1,3,2],2),[3,1]),(([1,2,2],1),[2])],'''from collections import Counter
from heapq import nlargest
freq = Counter(a)
return nlargest(k, freq, key=lambda x:(freq[x],-x))''')
add(48,'a, target','Distinct keys guarantee at least one sorted half. Check whether the target lies inside that half before discarding the other.',[(([4,5,6,1,2,3],2),4),(([1],2),-1),(([],0),-1)],'''l, r = 0, len(a)-1
while l <= r:
    m = (l+r)//2
    if a[m] == target:
        return m
    if a[l] <= a[m]:
        left = a[l] <= target < a[m]
    else:
        left = not (a[m] < target <= a[r])
    if left:
        r = m-1
    else:
        l = m+1
return -1''')
add(49,'grid','Seed the queue with every rotten fruit at minute zero. Mark a cell as soon as it enters the queue so two neighbors cannot count it twice.',single(([[2,1],[0,1]],2),([[2,0,1]],-1),([[0]],0)),'''from collections import deque
q = deque()
fresh = t = 0
for i,row in enumerate(grid):
    for j,x in enumerate(row):
        if x == 2:
            q.append((i,j,0))
        fresh += x == 1
while q:
    i,j,t = q.popleft()
    for x,y in [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]:
        if 0 <= x < len(grid) and 0 <= y < len(grid[x]) and grid[x][y] == 1:
            grid[x][y] = 2
            fresh -= 1
            q.append((x,y,t+1))
return -1 if fresh else t''')
for i in (50,72):
 add(i,'a','Take exactly the queue length measured before expanding children. The next level then starts with a clean queue. '+('Reverse only the output of alternate levels.' if i==50 else 'The last item per level is the rightmost visible node.'),single(([1,2,3,None,5],[[1],[3,2],[5]] if i==50 else [1,3,5]),([],[])),'''root = tree(a)
q = deque([root] if root else [])
out = []
while q:
    level = []
    for _ in range(len(q)):
        node = q.popleft()
        level.append(node.v)
        for child in (node.left, node.right):
            if child:
                q.append(child)
    out.append('''+('level[::-1] if len(out)%2 else level' if i==50 else 'level[-1]')+''')
return out''',tree)
add(51,'ops','Use valid push, pop, top and min commands. Return the results of top and min. Each entry remembers the minimum at its own depth, including repeated minima.',single(([['push',4],['push',2],['min'],['pop'],['min']],[2,4]),([['push',1],['top']],[1])),'''stack, out = [], []
for cmd,*args in ops:
    if cmd == 'push':
        x = args[0]
        stack.append((x,min(x,stack[-1][1]) if stack else x))
    elif cmd == 'pop':
        stack.pop()
    else:
        out.append(stack[-1][int(cmd == 'min')])
return out''')
add(52,'a','Each new value doubles the power set. List the old subsets first, then append copies containing this value.',single(([1,2],[[],[1],[2],[1,2]]),([],[[]])),'''out = [[]]
for x in a:
    out += [s+[x] for s in out]
return out''')
add(53,'words','A signature of 26 counts uniquely identifies a lowercase anagram class. Preserve the order of each first occurrence.',single((['eat','bat','tea'],[['eat','tea'],['bat']]),(['',''],[['','']])),'''groups = {}
for word in words:
    counts = [0]*26
    for c in word:
        counts[ord(c)-97] += 1
    groups.setdefault(tuple(counts), []).append(word)
return list(groups.values())''')
add(54,'a, target','Keep choices nondecreasing for unique sequences. Reuse the same index on recursion. Positive candidates ensure termination. Return combinations in lexicographic order.',[(([2,3,7],7),[[2,2,3],[7]]),(([3],2),[]),(([1],0),[[]])],'''a = sorted(set(a))
path, out = [], []
def visit(start, left):
    if left == 0:
        out.append(path.copy())
        return
    for j in range(start,len(a)):
        if a[j] > left:
            break
        path.append(a[j])
        visit(j,left-a[j])
        path.pop()
visit(0,target)
return out''')
add(55,'a','Move slow by one and fast by two, then reverse the second half. For odd lengths skip the middle node. This function consumes a temporary list.',single(([1,2,1],True),([1,2],False),([],True)),'''head = slow = fast = chain(a)
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
other = reverse(slow.next if fast else slow)
while other:
    if other.val != head.val:
        return False
    head, other = head.next, other.next
return True''',chain+reverse)
add(56,'a, target','Process sums backward so one occurrence cannot create several copies of itself. Sum zero is reachable with the empty set.',[(([3,5,8],6),False),(([1,2],3),True),(([],0),True)],'''dp = [True]+[False]*target
for x in a:
    for j in range(target,x-1,-1):
        dp[j] |= dp[j-x]
return dp[target]''')
add(57,'ops','Store an end marker at complete words. For startsWith, reaching the node is enough. Collect only query results.',single(([['insert','cat'],['startsWith','ca'],['search','ca'],['search','cat']],[True,False,True]),([['search','x']],[False])),'''root, out = {}, []
for cmd,word in ops:
    node = root
    if cmd == 'insert':
        for ch in word:
            node = node.setdefault(ch,{})
        node['#'] = True
    else:
        for ch in word:
            if ch not in node:
                out.append(False)
                break
            node = node[ch]
        else:
            out.append(cmd == 'startsWith' or '#' in node)
return out''')
for i in (58,100):
 helper='''from collections import OrderedDict, defaultdict
buckets = defaultdict(OrderedDict)
data, out = {}, []
least = 0
for cmd,key,*args in ops:
    if key in data:
        old, value = data[key]
        del buckets[old][key]
        if not buckets[old]:
            del buckets[old]
            if least == old:
                least += 1
        f = old+1
        if cmd == 'get':
            out.append(value)
        else:
            value = args[0]
    elif cmd == 'get':
        out.append(-1)
        continue
    else:
        if not capacity:
            continue
        if len(data) == capacity:
            removed,_ = buckets[least].popitem(last=False)
            del data[removed]
            if not buckets[least]:
                del buckets[least]
        f = least = 1
        value = args[0]
    data[key] = (f,value)
    buckets[f][key] = None
return out''' if i==100 else '''from collections import OrderedDict
cache, out = OrderedDict(), []
for cmd,key,*args in ops:
    if cmd == 'put':
        cache[key] = args[0]
    else:
        out.append(cache.get(key,-1))
    if key in cache:
        cache.move_to_end(key)
    if len(cache) > capacity:
        cache.popitem(last=False)
return out'''
 add(i,'capacity, ops','Return get results, using −1 on a miss. A put on an existing key counts as a use. '+('Track frequency buckets in recency order. Evict the oldest entry in the least frequent bucket. Delete empty buckets to bound memory.' if i==100 else 'Move each used key to the end. The first remaining key is always the least recently used.'),[((2,[['put',1,5],['get',1],['put',2,6],['put',3,7],['get',1]]),[5,5 if i==100 else -1]),((0,[['put',1,5],['get',1]]),[-1])],helper)
add(59,'a','The stack top is the last element. Reverse the shorter stack recursively and insert the removed element at its bottom. Each insertion costs linear work.',single(([1,2,3],[3,2,1]),([],[])),'''def bottom(x):
    if not a:
        a.append(x)
        return
    y = a.pop()
    bottom(x)
    a.append(y)
if a:
    x = a.pop()
    solve(a)
    bottom(x)
return a''')
add(60,'power, monsters','An affordable monster cannot reduce power. If the first remaining requirement exceeds power, all remaining monsters are out of reach.',[((2,[[4,1],[2,2]]),2),((0,[[1,3]]),0)],'''wins = 0
for need,gain in sorted(monsters):
    if power < need:
        break
    wins += 1
    power += gain
return wins''')
add(61,'s','A border is a proper prefix that is also a suffix. Subtracting the longest border gives a period. Only an exact multiple containing at least two copies qualifies.',single(('ababab',2),('aaaa',3),('abc',0)),'''pi = [0]*len(s)
total = 0
for i in range(1,len(s)):
    j = pi[i-1]
    while j and s[j] != s[i]:
        j = pi[j-1]
    j += s[i] == s[j]
    pi[i] = j
    period = i+1-j
    if j and (i+1)%period == 0:
        total += 1
return total''')
add(62,'a, k','Close a segment at its first qualifying end. Any later cut can only reduce the available suffix. Remove prime factors repeatedly without multiplying large numbers.',[(([2,3,6],2),2),(([4,8],2),0)],'''m = max(a,default=1)
spf = list(range(m+1))
for d in range(2,m+1):
    if spf[d] == d:
        for x in range(d*d,m+1,d):
            if spf[x] == x:
                spf[x] = d
seen, count = set(), 0
for x in a:
    while x > 1:
        seen.add(spf[x])
        x //= spf[x]
    if len(seen) >= k:
        count += 1
        seen.clear()
return count''')
add(63,'n, k','The final run of ones is sufficient history. Appending zero combines all states into state zero. Discard a run that would reach k.',[((3,2),5),((4,1),1),((0,3),1)],'''mod = 10**9+7
dp = [1]+[0]*(k-1)
for _ in range(n):
    dp = [sum(dp)%mod]+dp[:-1]
return sum(dp)%mod''')
add(64,'a, c','Keep the best sum for each final parity. A lower sum with the same parity can never overtake it on the same future choices.',[(([3,2,5],2),8),(([-2,-3],1),-2)],'''best = [-float('inf')]*2
for x in a:
    p = x%2
    best[p] = max(best[p], x, best[p]+x, best[1-p]+x-c)
return max(best)''')
add(65,'n, k','Only 11 gives an odd product. Include both single-bit seeds even when k is zero. Each transition appends exactly one bit.',[((2,1),3),((1,0),2),((3,0),1)],'''mod = 10**9+7
dp = [[1,1]]+[[0,0] for _ in range(k)]
for _ in range(n-1):
    nxt = [[0,0] for _ in range(k+1)]
    for j,row in enumerate(dp):
        for last,count in enumerate(row):
            for bit in (0,1):
                t = j + (last*bit == 0)
                if t <= k:
                    nxt[t][bit] = (nxt[t][bit]+count)%mod
    dp = nxt
return sum(dp[k])%mod''')
add(67,'a, b','A cell counts edits between two prefixes. Equal characters extend the diagonal for free. Otherwise pay one after deleting, inserting or replacing.',[(('cat','cut'),1),(('','abc'),3),(('same','same'),0)],'''m, n = len(a), len(b)
dp = [[0]*(n+1) for _ in range(m+1)]
for i in range(m+1):
    dp[i][0] = i
for j in range(n+1):
    dp[0][j] = j
for i in range(1,m+1):
    for j in range(1,n+1):
        dp[i][j] = (dp[i-1][j-1] if a[i-1] == b[j-1]
                    else 1+min(dp[i-1][j-1],dp[i-1][j],dp[i][j-1]))
return dp[m][n]''')
add(68,'weights, values, cap','For each capacity, compare skipping the item with taking its value plus a smaller capacity from the previous layer. Descend to keep that layer intact.',[(([2,3,4],[4,5,7],5),9),(([1],[5],2),5),(([],[],0),0)],'''dp = [0]*(cap+1)
for w,v in zip(weights,values):
    for j in range(cap,w-1,-1):
        dp[j] = max(dp[j],dp[j-w]+v)
return dp[cap]''')
add(69,'s, words','Reachable prefix lengths are possible word boundaries. From each boundary test a full dictionary word before marking its end. Assume nonempty dictionary entries.',[(('applepenapple',['apple','pen']),True),(('ab',['a']),False),(('',[]),True)],'''ok = [True]+[False]*len(s)
for i in range(len(s)):
    if ok[i]:
        for word in words:
            if s.startswith(word,i):
                ok[i+len(word)] = True
return ok[-1]''')
add(71,'a, p, q','In a BST with distinct keys and both targets present, descent is necessary only while both keys lie strictly on the same side. Return the ancestor value.',[(([6,2,8],2,8),6),(([6,2,8,1,4],1,2),2)],'''node = tree(a)
while node:
    if node.v > max(p,q):
        node = node.left
    elif node.v < min(p,q):
        node = node.right
    else:
        return node.v''',tree)
add(73,'a','Odd totals are impossible. For nonnegative numbers, a subset with half the total automatically leaves another half. Descending updates avoid reusing a number.',single(([1,5,11,5],True),([1,2,4],False),([1,2,5],False)),'''total = sum(a)
if total%2:
    return False
k = total//2
dp = [True]+[False]*k
for x in a:
    for j in range(k,x-1,-1):
        dp[j] |= dp[j-x]
return dp[k]''')
add(74,'s','At each position, try a nonzero single digit and a two-digit number between 10 and 26. In 06 neither choice works for the whole string.',single(('226',3),('06',0),('10',1),('100',0)),'''prev, cur = 0, 1
for i,c in enumerate(s):
    ways = cur if c != '0' else 0
    if i and 10 <= int(s[i-1:i+1]) <= 26:
        ways += prev
    prev, cur = cur, ways
return cur if s else 0''')
add(75,'m, n','All top-row cells have one path. Updating left to right adds the current left neighbor to the previous row value still at this position. Use positive dimensions.',[((2,3),3),((1,4),1),((3,3),6)],'''dp = [1]*n
for _ in range(1,m):
    for j in range(1,n):
        dp[j] += dp[j-1]
return dp[-1]''')
add(76,'n','Return the number of valid boards. Two queens share a diagonal when row minus column or row plus column is equal. Undo all three marks after a branch.',single((1,1),(3,0),(4,2)),'''cols, down, up = set(), set(), set()
def search(r):
    if r == n:
        return 1
    count = 0
    for c in range(n):
        if c in cols or r-c in down or r+c in up:
            continue
        cols.add(c)
        down.add(r-c)
        up.add(r+c)
        count += search(r+1)
        cols.remove(c)
        down.remove(r-c)
        up.remove(r+c)
    return count
return search(0)''')
add(77,'a, b','Search the smaller array for a cut giving the left side half the elements, rounded up. The largest left element cannot exceed the smallest right element. Use infinities at empty boundaries.',[(([1,3],[2,4]),2.5),(([],[2]),2),(([1,2],[3]),2)],'''if len(a) > len(b):
    a,b = b,a
m,n = len(a),len(b)
lo,hi = 0,m
inf = float('inf')
while lo <= hi:
    i = (lo+hi)//2
    j = (m+n+1)//2-i
    x,y = a[i-1] if i else -inf, b[j-1] if j else -inf
    u,v = a[i] if i<m else inf, b[j] if j<n else inf
    if x > v:
        hi = i-1
    elif y > u:
        lo = i+1
    elif (m+n)%2:
        return max(x,y)
    else:
        return (max(x,y)+min(u,v))/2''')
add(78,'s, t','Track the missing count including duplicates. A negative frequency is a surplus. Shrink while all copies are present, keeping the earliest shortest window. Return an empty string if impossible.',[(('ADOBECODEBANC','ABC'),'BANC'),(('a','aa'),''),(('baa','aa'),'aa')],'''from collections import Counter
if not t:
    return ''
need, missing = Counter(t), len(t)
l = start = 0
size = len(s)+1
for r,c in enumerate(s):
    missing -= need[c] > 0
    need[c] -= 1
    while missing == 0:
        if r-l+1 < size:
            start, size = l, r-l+1
        need[s[l]] += 1
        missing += need[s[l]] > 0
        l += 1
return s[start:start+size] if size <= len(s) else '' ''')
add(79,'grid','Accumulate column heights of consecutive ones. Popping a taller bar reveals the first lower boundary to its left. A zero sentinel completes the final run.',single(([[1,0,1],[1,1,1]],3),([[1,1],[1,1]],4),([],0)),'''if not grid:
    return 0
h = [0]*(len(grid[0])+1)
best = 0
for row in grid:
    for j,x in enumerate(row):
        h[j] = h[j]+1 if x else 0
    stack = [-1]
    for j,height in enumerate(h):
        while stack[-1] != -1 and h[stack[-1]] > height:
            v = h[stack.pop()]
            best = max(best, v*(j-stack[-1]-1))
        stack.append(j)
return best''')
add(80,'s','Maintain unmatched opening positions above a base index. An unmatched closing bracket moves that base. A match spans everything after the current stack top.',single((')()())',4),('(()',2),('',0)),'''stack, best = [-1], 0
for i,c in enumerate(s):
    if c == '(':
        stack.append(i)
    else:
        stack.pop()
        if not stack:
            stack.append(i)
        else:
            best = max(best,i-stack[-1])
return best''')
add(81,'start, end, words','Keep all parents reached within the same BFS distance. Remove newly visited words only after finishing a layer. Reconstruct in lexicographic order. Use lowercase words of equal length.',[(('hit','cog',['hot','dot','dog','lot','log','cog']),[['hit','hot','dot','dog','cog'],['hit','hot','lot','log','cog']]),(('a','c',['b']),[])],'''from collections import defaultdict
left = set(words)-{start}
layer, parents = {start}, defaultdict(list)
while layer and end not in layer:
    nxt = set()
    for w in layer:
        for i in range(len(w)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                v = w[:i]+c+w[i+1:]
                if v in left:
                    parents[v].append(w)
                    nxt.add(v)
    left -= nxt
    layer = nxt
path, out = [end], []
def build(v):
    if v == start:
        out.append(path[::-1])
    for u in parents[v]:
        path.append(u)
        build(u)
        path.pop()
build(end)
return sorted(out)''')
add(82,'s','Process increasing right endpoints so the inner interval is already known. If the last part is a palindrome, extend the optimal prefix with one cut. A −1 seed removes the extra cut at the start.',single(('aab',1),('aba',0),('',0)),'''n = len(s)
pal = [[False]*n for _ in s]
cuts = list(range(-1,n))
for r in range(n):
    for l in range(r+1):
        if s[l] == s[r] and (r-l<2 or pal[l+1][r-1]):
            pal[l][r] = True
            cuts[r+1] = min(cuts[r+1],1+cuts[l])
return max(0,cuts[-1])''')
add(83,'a','The smaller known boundary already has a wall at least as high across the interval. Resolve one position there before advancing inward.',single(([3,0,2,0,4],7),([1,2,3],0),([],0)),'''l,r = 0,len(a)-1
low = high = water = 0
while l <= r:
    low, high = max(low,a[l]), max(high,a[r])
    if low <= high:
        water += low-a[l]
        l += 1
    else:
        water += high-a[r]
        r -= 1
return water''')
add(85,'a, k','Require k ≥ 1. Locate the end of a complete block before changing pointers. Connect the old first node to the successor and make it the next predecessor.',[(([1,2,3,4,5],2),[2,1,4,3,5]),(([1],3),[1]),(([],1),[])],'''before = dummy = Node(0,chain(a))
while True:
    end = before
    for _ in range(k):
        end = end.next
        if not end:
            return values(dummy.next)
    after = end.next
    prev, cur = after, before.next
    first = cur
    while cur is not after:
        nxt = cur.next
        cur.next = prev
        prev,cur = cur,nxt
    before.next = prev
    before = first''',chain)
add(87,'a','Record LIS lengths ending at each position from both directions. A valid peak needs two nontrivial arms. Count its value once and return −1 if no peak exists.',single(([1,3,2,4],1),([1,2,3],-1),([1,2,1],0)),'''from bisect import bisect_left
def arm(seq):
    tails, sizes = [], []
    for x in seq:
        j = bisect_left(tails,x)
        if j == len(tails):
            tails.append(x)
        else:
            tails[j] = x
        sizes.append(j+1)
    return sizes
pairs = zip(arm(a),arm(a[::-1])[::-1])
best = max((l+r-1 for l,r in pairs if min(l,r)>1),default=0)
return len(a)-best if best else -1''')
add(88,'s','Equal ends already match. Otherwise mirror either endpoint with an insertion, then solve the shorter interval. Fill shorter lengths first.',single(('abc',2),('abca',1),('aba',0)),'''n = len(s)
dp = [[0]*n for _ in s]
for width in range(2,n+1):
    for i in range(n-width+1):
        j = i+width-1
        dp[i][j] = (dp[i+1][j-1] if s[i] == s[j]
                    else 1+min(dp[i+1][j],dp[i][j-1]))
return dp[0][-1] if s else 0''')
add(89,'a','Use nonnegative integers. A smaller tail may lack a required bit, so ordinary LIS pruning fails. Compare all earlier endpoints instead.',single(([1,2,3,5],3),([1,2,4],1),([],0)),'''dp = [1]*len(a)
for i,x in enumerate(a):
    for j in range(i):
        if a[j] < x and a[j]&x:
            dp[i] = max(dp[i],dp[j]+1)
return max(dp,default=0)''')
add(90,'a, bits','Count a pair only at its most significant differing bit. Choose one orientation across all groups at this bit because the XOR mask is global. Keep relative order within each subgroup.',[(([2,1,3],2),1),(([3,2,1,0],2),0),(([1,1],1),0)],'''groups = [a]
total = 0
for b in reversed(range(bits)):
    cost, nxt = [0,0], []
    for group in groups:
        parts = [[],[]]
        for x in group:
            v = (x>>b)&1
            cost[v] += len(parts[1-v])
            parts[v].append(x)
        nxt.extend(p for p in parts if p)
    total += min(cost)
    groups = nxt
return total''')
add(91,'s, k','Try every final flip position and also no flip. At each output index the earliest remaining copy of the desired bit costs the fewest adjacent swaps. A Fenwick tree counts how many live positions precede it.',[(('1100',1),'0010'),(('111',0),'011'),(('010',8),'000')],'''from collections import deque
n, best = len(s), s
for flip in range(n+1):
    pos = [deque(),deque()]
    for j,c in enumerate(s):
        pos[int(c)].append(j+1)
    bit = [j & -j for j in range(n+1)]
    budget, out = k, []
    for i in range(n):
        want = int(i == flip)
        cost = n
        if pos[want]:
            j = pos[want][0]-1
            cost = 0
            while j:
                cost += bit[j]
                j -= j & -j
        if pos[want] and cost <= budget:
            budget -= cost
            out.append('0')
        else:
            want ^= 1
            out.append('1')
        j = pos[want].popleft()
        while j <= n:
            bit[j] -= 1
            j += j & -j
    best = min(best,''.join(out))
return best''')
add(92,'a, k','For a gap bound d, every tall cell forces lower bounds that decay by d per step. Two sweeps compute the smallest allowed heights. Feasibility increases as d increases.',[(([1,5,1],4),2),(([1,5,1],8),0),(([9],0),0)],'''lo = 0
hi = max((abs(x-y) for x,y in zip(a,a[1:])),default=0)
while lo < hi:
    d = (lo+hi)//2
    h = a.copy()
    for i in range(1,len(a)):
        h[i] = max(h[i],h[i-1]-d)
    for i in range(len(a)-2,-1,-1):
        h[i] = max(h[i],h[i+1]-d)
    if sum(h)-sum(a) <= k:
        hi = d
    else:
        lo = d+1
return lo''')
add(93,'heroes, villains, k','If the smallest remaining pair fits, swapping crossed matches to use that pair preserves the count. Otherwise the smaller value is too far from every remaining opponent.',[(([2,7],[3,4],1),1),(([3,2],[2,3],0),2)],'''a,b = sorted(heroes),sorted(villains)
i = j = count = 0
while i<len(a) and j<len(b):
    if a[i]+k < b[j]:
        i += 1
    elif b[j]+k < a[i]:
        j += 1
    else:
        count += 1
        i += 1
        j += 1
return count''')
add(94,'a, k','Require 1 ≤ k ≤ n. A last cut at l leaves a prefix of length l for one fewer part. Maintain the running range to avoid rescanning the last segment.',[(([1,3,4],2),2),(([4,1,4],1),3),(([1,2],2),0)],'''n = len(a)
dp = [0]+[float('inf')]*n
for _ in range(k):
    nxt = [float('inf')]*(n+1)
    for r,x in enumerate(a):
        low = high = x
        for l in range(r,-1,-1):
            low,high = min(low,a[l]),max(high,a[l])
            cost = high-low+abs(x-a[l])
            nxt[r+1] = min(nxt[r+1],dp[l]+cost)
    dp = nxt
return dp[n]''')
add(95,'a, m','Every valid last part starts among the last m positions. OR only accumulates bits when extending backward. m must be positive.',[(([1,1,2],2),3),(([2,3],1),5),(([],1),0)],'''dp = [0]+[float('inf')]*len(a)
for r in range(len(a)):
    mask = 0
    for l in range(r,max(-1,r-m),-1):
        mask |= a[l]
        dp[r+1] = min(dp[r+1],dp[l]+mask)
return dp[-1]''')
add(96,'n, edges','Vertices are numbered 0 through n−1 and the input is acyclic. Reverse a parent-first traversal to compute subtree sizes. Test against the current tree size, excluding unrelated components.',[((4,[[0,1],[1,2],[2,3]]),1),((5,[[0,1],[1,2],[2,3]]),1),((2,[[0,1]]),0)],'''prime = [False,False]+[True]*n
for d in range(2,n+1):
    if prime[d]:
        for x in range(d*d,n+1,d):
            prime[x] = False
g = [[] for _ in range(n)]
for u,v in edges:
    g[u].append(v)
    g[v].append(u)
parent, size = [-1]*n, [1]*n
count = 0
for root in range(n):
    if parent[root] >= 0:
        continue
    parent[root] = root
    order = [root]
    for u in order:
        for v in g[u]:
            if parent[v] < 0:
                order.append(v)
                parent[v] = u
    for u in reversed(order[1:]):
        count += prime[size[u]] and prime[len(order)-size[u]]
        size[parent[u]] += size[u]
return count''')
add(97,'a','Let dp[i][x] be the most pieces covering i items with final MEX x. A new segment may follow any smaller or equal MEX. Seed an imaginary zero before the first piece.',single(([0,1],1),([1,0],2),([0,0,0],3)),'''n = len(a)
dp = [[-1]*(n+1) for _ in range(n+1)]
dp[0][0] = 0
for i in range(n):
    seen, mex = set(), 0
    for j in range(i,n):
        seen.add(a[j])
        while mex in seen:
            mex += 1
        prev = max(dp[i][:mex+1])
        if prev >= 0:
            dp[j+1][mex] = max(dp[j+1][mex],prev+1)
return max(dp[n])''')
add(98,'n, m, g, limit','At each step only the previous value matters. Odd one-based pair starts use gcd, even starts use lcm. The inequalities are strict.',[((2,2,1,3),1),((1,4,1,3),4),((3,2,1,3),2)],'''from math import gcd
mod = 10**9+7
dp = [0]+[1]*m
for i in range(1,n):
    nxt = [0]*(m+1)
    for x in range(1,m+1):
        for y in range(1,m+1):
            d = gcd(x,y)
            valid = d > g if i%2 else x//d*y < limit
            if valid:
                nxt[y] = (nxt[y]+dp[x])%mod
    dp = nxt
return sum(dp)%mod''')
add(99,'a, k','Keep counts for exactly t moves. Read the shifted column but write to the unshifted destination. Reusing the old layer for writes would allow extra moves.',[(([[1,0],[0,1]],2),1),(([[1,0],[0,1]],1),0),(([[1]],0),1)],'''n = len(a)
dp = [1]+[0]*(n-1)
for t in range(k):
    nxt = [0]*n
    for u in range(n):
        for v in range(n):
            if a[u][(v+t)%n]:
                nxt[v] = (nxt[v]+dp[u])%1000000007
    dp = nxt
return dp[-1]''')
add(101,'words','Only the first unequal pair of letters constrains order. Reject a long word placed before its own prefix. Return the lexicographically smallest valid order, or an empty string if impossible.',single((['ba','bc','ac'],'bac'),(['ab','a'],''),(['a','b','a'],''),(['abc'],'abc')),'''from heapq import heapify, heappush, heappop
g = {c:set() for w in words for c in w}
deg = dict.fromkeys(g,0)
for a,b in zip(words,words[1:]):
    for x,y in zip(a,b):
        if x != y:
            if y not in g[x]:
                g[x].add(y)
                deg[y] += 1
            break
    else:
        if len(a)>len(b):
            return ''
ready = [x for x in g if not deg[x]]
heapify(ready)
out = []
while ready:
    x = heappop(ready)
    out.append(x)
    for y in g[x]:
        deg[y] -= 1
        if deg[y] == 0:
            heappush(ready,y)
return ''.join(out) if len(out)==len(g) else '' ''')
add(102,'lists','Every smallest unseen item is a current head. Use the list index as a tie breaker so equal keys never require comparing node objects.',single(([[1,4],[2,3],[]],[1,2,3,4]),([[1],[1]],[1,1]),([],[])),'''from heapq import heappush, heappop
heap = []
for i,a in enumerate(lists):
    if a:
        heappush(heap,(a[0],i,chain(a)))
tail = dummy = Node(0)
while heap:
    _,i,node = heappop(heap)
    tail.next = node
    tail = node
    if node.next:
        heappush(heap,(node.next.val,i,node.next))
return values(dummy.next)''',chain)
add(103,'a','Use integer values. A null token distinguishes a missing left child from a missing right child. Decode in the same preorder. Return the serialized string after checking a round trip.',single(([1,None,2],'1,#,2,#,#'),([],'#'),([3,2],'3,2,#,#,#')),'''def encode(root):
    out = []
    def visit(x):
        if not x:
            out.append('#')
            return
        out.append(str(x.v))
        visit(x.left)
        visit(x.right)
    visit(root)
    return ','.join(out)
def decode(tokens):
    x = next(tokens)
    if x == '#':
        return None
    node = Node(int(x))
    node.left = decode(tokens)
    node.right = decode(tokens)
    return node
s = encode(tree(a))
assert encode(decode(iter(s.split(',')))) == s
return s''',tree)
