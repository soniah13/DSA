def zero_one(weight, profit, capacity, index):
    if index == len(weight):
        return 0
    if weight[index] > capacity:
        return zero_one(weight, profit, capacity, index + 1)
    take = profit[index] + zero_one(weight, profit, capacity - weight[index], index + 1)
    leave = zero_one(weight, profit, capacity, index + 1)
    return max(take,leave)

weight = [1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,1,3,4,5,]
profit = [10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,10,40,70,100,]
capacity = 8
print(zero_one(weight,profit,capacity,0))


# package main

# import "fmt"

# func zeroOne(weight []int, profit []int, capacity int, index int, memo [][]int) int {
#  // Base case: no more items or no capacity left
#  if index == len(weight) || capacity <= 0 {
#   return 0
#  }

#  // check cache
#  if memo[index][capacity] != -1 {
#   return memo[index][capacity]
#  }

#  // if item is too heavy, skip it
#  if weight[index] > capacity {
#   memo[index][capacity] = zeroOne(weight, profit, capacity, index+1, memo)
#   return memo[index][capacity]
#  }

#  // choose between taking or leaving the item
#  take := profit[index] + zeroOne(weight, profit, capacity-weight[index], index+1, memo)
#  leave := zeroOne(weight, profit, capacity, index+1, memo)

#  // store the result before returning
#  memo[index][capacity] = max(take, leave)
#  return memo[index][capacity]
# }

# func main() {
#  weight := []int{1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5, 1, 3, 4, 5}
#  profit := []int{10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100, 10, 40, 70, 100}
#  capacity := 8

#  memo := make([][]int, len(weight))
#  for i := range memo {
#   memo[i] = make([]int, capacity)
#   for j := range memo[i] {
#    memo[i][j] = -1
#   }
#  }

#  result := zeroOne(weight, profit, capacity, 0, memo)
#  fmt.Println("Max Profit:", result)
# }