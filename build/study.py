roles={
'se':('Systems Engineer','Aptitude, pseudocode and coding basics','Build speed without losing marks to small tracing errors.',[
('Arithmetic and logic','Practice ratios, averages and work rates. Translate each question into units before calculating. Then solve the aptitude quiz without a calculator.',[1,3,5,6]),
('Trace the loop','Draw columns for the index, accumulator and output. Check the first and last iteration. Read one short passage and summarize its central claim.',[7,8,10,13]),
('Core CS and communication','Explain your project in 90 seconds. Sketch two database tables and write a join. Review the difference between overloading and overriding.',[14,17,23,25])], [3,8],45),
'dse':('Digital Specialist Engineer','Hashing, windows and introductory DP','Move from nested loops to linear scans and defend the improvement.',[
('Lookups and ordering','Compare sorting with a frequency map. State what happens to duplicates and whether your solution changes the input.',[10,11,16,28]),
('Window boundaries','Write down what makes the current interval valid. Move the left end only when that condition breaks. Test a repeated character at both ends.',[36,39,40,48]),
('Reusable states','Solve a small target by hand. Compare counting combinations with minimizing coins. Practice explaining why the loop order changes the answer.',[45,56,42,66])],[28,36,66],90),
'sp-l1':('Specialist Programmer L1','Search, recursion and graph traversal','Turn a problem statement into a precise model before you code.',[
('Search and recursion','Write the stopping condition first. Contrast searching a rotated array with branching over all subsets. Account for the cost of copying each result.',[36,37,48,52]),
('Graph representations','Build an adjacency list from dependencies. Compare an ordinary BFS queue with a queue seeded from multiple sources. Draw a cycle and test disconnected nodes.',[43,49,50,72]),
('State transitions','Name each DP state in one sentence. Write its base case and test whether the same item may be chosen twice.',[42,66,68,70])],[36,43,70],120),
'sp-l2':('Specialist Programmer L2','Dynamic programming and optimization','Practice moving from a correct recurrence to a faster algorithm.',[
('State design','Compare grid, string and subset states. Sketch a full table before compressing a dimension. Explain which neighboring cells must remain unchanged.',[56,67,69,73]),
('Prove the speedup','Use a sorted frontier for LIS and binary search for a feasible maximum. Construct a counterexample for greedy selection by profit alone.',[70,84,86,87]),
('Maintain a useful order','Implement a cache with constant-time lookup and eviction. Next use a deque for a moving maximum. Explain why a discarded candidate cannot win later.',[58,78,83,104])],[70,84,104],150),
'sp-l3':('Specialist Programmer L3','Advanced graphs, bitwise logic and DP','Combine techniques and justify each pruning rule under pressure.',[
('Expanded graph states','Track both position and resources. Compare two routes to one cell, one shorter and the other with more budget. Decide when either dominates.',[43,81,99,105]),
('Partition and bit arguments','Start from a quadratic partition DP. Separate costs that depend only on the last segment. For XOR, prove why the highest differing bit determines the result.',[84,89,90,94]),
('Timed synthesis','Implement one optimized solution from memory. Check bounds, amortized cost and unreachable cases. Explain a simpler fallback and when it would time out.',[79,86,100,104])],[43,86,104,105],180)}
quiz="""Quantitative aptitude|A price rises 20% then falls 20%. What is the net change?|4% loss|No change|4% gain|Start with 100. It becomes 120 and then 96.
Quantitative aptitude|A finishes in 6 days and B in 12. Together?|4 days|9 days|3 days|Their daily rates add to 1/6 + 1/12 = 1/4.
Quantitative aptitude|Five values average 18. Remove 10. New mean?|20|16|22|The original total is 90. Divide the remaining 80 by four.
Quantitative aptitude|A bag has 3 red and 2 blue balls. Probability of two reds without replacement?|3/10|9/25|2/5|Multiply 3/5 by 2/4 as the first draw removes one red.
Reasoning|All coders read. Some readers run. What follows?|No definite overlap between coders and runners|All coders run|Some coders run|The running readers could all be outside the coder group.
Reasoning|A faces north, turns right twice and left once. Final direction?|East|West|South|North to east to south to east.
Reasoning|If completing a test implies receiving an email and no email arrived, what follows under that rule?|The test was not completed|The test was completed|Nothing follows|Use the contrapositive of the stated implication.
Verbal|Choose the verb. Each of the submissions ___ a timestamp.|has|have|having|Each takes a singular verb.
Verbal|Which sentence is concise and grammatical?|We postponed the test because it rained.|We postponed the test due to the reason because it rained.|We postpones the test because it rained.|Because directly introduces the cause and the verbs agree.
Pseudocode|x = 1. For i from 1 through 3 set x = 2x + i. Final x?|19|15|17|The three updates produce 3, 8 and 19.
Pseudocode|While n > 0 replace n by floor(n/2). Iterations for n = 16?|5|4|8|The loop visits 16, 8, 4, 2 and 1 before stopping.
Pseudocode|For i = 0 through 4, add i only if i mod 2 equals 0. Start at 0. Result?|6|4|10|Add 0, 2 and 4.
DSA|Which traversal finds minimum hops in an unweighted graph?|BFS|DFS|Inorder|The queue processes vertices in nondecreasing distance.
DSA|Why traverse capacities backwards in 0/1 knapsack?|Prevent reuse of the same item|Sort items implicitly|Reduce time to linear|Earlier capacities still refer to the previous item layer.
DSA|Which structure gives a sliding maximum in linear total time?|Monotonic deque|Sorted array with shifts|Stack alone|Each index enters once and leaves at most once.
Core CS|Which SQL clause filters groups after aggregation?|HAVING|WHERE|ORDER BY|WHERE filters rows before grouping. HAVING can test COUNT or SUM.
Core CS|What is shared by threads in one process?|Heap|Call stack|Program counter|Each thread has its own execution state but can reference shared heap objects.
Core CS|Which Java feature selects an overridden instance method at runtime?|Dynamic dispatch|Overloading|Static method hiding|The actual receiver type determines which override runs.
Core CS|Which property makes a transaction all or nothing?|Atomicity|Isolation|Durability|Failure rolls back partial writes. Durability concerns committed writes.
Core CS|What does TCP provide for an established connection?|Ordered byte stream|Guaranteed latency|Preserved application message boundaries|TCP sequences bytes. Applications define their own message framing.""".splitlines()
interview="""Java|Does Java pass objects by reference?|Java copies the value of a reference. A method can mutate the referenced list, but assigning a new list to its parameter leaves the caller’s variable pointing at the original list.
Java|When would you use an interface instead of an abstract class?|Use an interface for a capability shared across unrelated classes, such as Comparable. Use an abstract base for closely related types that share construction and state. A class can implement multiple interfaces.
Java|Why override hashCode when overriding equals?|Equal keys must have equal hashes so a hash map searches the correct bucket. Avoid changing fields used for hashing while a key is stored.
SQL|Find students with no submissions.|SELECT s.id FROM students s LEFT JOIN submissions t ON t.student_id = s.id WHERE t.id IS NULL. Assume t.id is a non-null primary key. The outer join keeps unmatched students.
SQL|Why might an index slow an application?|A B-tree helps selective lookups. Writes must also maintain the index. Compare the query plan and write latency before adding more indexes.
SQL|How would you prevent two bookings for the same seat?|Enforce uniqueness on the event and seat together. Insert inside a transaction and handle a uniqueness conflict. A separate availability check can race with another request.
Operating systems|What makes a deadlock possible?|Mutual exclusion, hold and wait, no preemption and circular wait must coexist. Acquiring locks in one global order prevents a circular wait.
Operating systems|How does a race condition arise?|Two threads can read the same counter before either writes. Both store the same incremented value. Use an atomic increment or protect the full read-modify-write operation.
Networks|What happens when you open an HTTPS page?|A browser may resolve the hostname through DNS, establish a secure connection, request HTML and fetch linked assets. With HTTP/2 over TCP, TLS authenticates the server and encrypts the exchange.
Networks|How would you handle a retried payment request?|Use a unique idempotency key tied to the customer and request. Store the outcome atomically so retries return the same result. Reconcile an uncertain outcome with the provider.
Projects|Walk me through a project you built.|Name the user and problem, trace one request from UI to database, explain a decision you owned and show how you tested failure. Use a real measurement only if you collected one.
Projects|How would you debug a slow page?|Reproduce it on a known network, separate server wait from download and rendering, locate the expensive step, change one variable and repeat the same measurement.
Algorithms|How do you explain a DP solution aloud?|Define the subproblem, seed the smallest input, list the choices, specify the evaluation order, then multiply the number of states by work per state. Trace one example.
Algorithms|When is binary search valid without a sorted array?|Search an ordered answer range if feasibility changes only once. For nonnegative partition sums a higher cap preserves every valid split, so search for the first feasible cap.""".splitlines()
