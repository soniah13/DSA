cache = dict()
def coinChange(amount, coins):
    if amount == 0:
        return 1
    if len(coins) == 0 and amount > 0:
        return 0
    if len(coins) == 1:
        if coins[0] > amount:
            return 0
        if amount%coins[0] != 0:
            return 0
        return 1
    if((amount, tuple(coins)) in cache.keys()):
        return cache[(amount, tuple(coins))]

    if coins[-1] <= amount:
        a = coinChange(amount - coins[-1], coins)
        b = coinChange(amount, coins[:-1])
        cache[(amount, tuple(coins))] = a+b
        return cache[(amount, tuple(coins))]
    return coinChange(amount, coins[:-1])

coins = [1,3,4,5,8,9,10,12,14,21,13,11,34,45,23,26,56]
amount = 70
print(coinChange(amount, coins))