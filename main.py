
#Pair Elements
class PairElements:
    def twoSum(self, nums, target):
        lookup = {}
        for i, num in enumerate(nums):
            if target - num in lookup:
                return (lookup[target - num], i)
            lookup[num] = i

# Taking input
value = int(input("Enter sum for which you want to make this search: "))

# Creating object and calling function
result = PairElements().twoSum((10, 20, 30, 40, 50, 60, 70), value)

if result:
    print("index1=%d, index2=%d" % result)
else:
    print("No such pair found.")