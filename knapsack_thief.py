def fractional_knapsack(capacity, items):
    items.sort(key = lambda x: x[0]/x[1], reverse=True)
    total_value = 0 
    for value, weight in items:
        if capacity >= weight:
            total_value += value 
            capacity -= weight
        else:
            total_value += value + (capacity/weight)
            capacity = 0
            break
        return total_value
    
items = [[60,10], [100,20], [150,40]]
print(fractional_knapsack(50, items))