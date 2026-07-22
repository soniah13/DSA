# the brute force approach with big O notation o(2^n)
def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
# print(fib(100))


# memoization(Top_down)  with big 0(n) both time and space
def fibonacci(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 1:
        return 1
    if n in memo:
        return memo[n]
    memo[n] = fibonacci(n-1, memo)+ fibonacci(n-2, memo)
    return memo[n]
# print(fibonacci(100))

# Bottom-Up approach
def fibo(n):
    if n <= 1:
        return 1
    if n == 2:
        return 1
    a,b = 1,1
    for i in range(2,n):
        c = a+b
        a = b
        b = c
    return c
# print(fibo(10000))

cache = dict()
def rob(nums):
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return max(nums[0], nums[1])
    if tuple(nums) in cache.keys():
        return cache[tuple(nums)]
    a = nums[-1] + rob(nums[:-2])
    b = rob(nums[:-1])
    cache[tuple(nums)] = max(a,b)
    return  cache[tuple(nums)]

nums = [2,7,9,3,1,3,5,7,9,2,5,1,7,9]
# print(rob(nums))

# bottom up approach to house robber challenge
def rob(nums):
    if len(nums) == 1:
        return nums[0]
    if len(nums) == 2:
        return max(nums[0], nums[1])
    a = 0
    b = 0
    for money in nums:
        current = max(money + b,a)
        b = a
        a = current
    return a
nums = [2,7,9,3,1,3,5,7,9,2,5,1,7,9]
print(rob(nums))
