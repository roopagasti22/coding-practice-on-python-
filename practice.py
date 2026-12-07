
class Solution:
    def twoSum(self, nums, target):

        hashmap = {}

        for i in range(len(nums)):

            complement = target - nums[i]

            if complement in hashmap:
                return [hashmap[complement], i]

            hashmap[nums[i]] = i

        return []


# Get input from user
nums = list(map(int, input("Enter array elements: ").split()))

target = int(input("Enter target: "))

# Create object
obj = Solution()

# Call function
result = obj.twoSum(nums, target)

print("Output:", result)
