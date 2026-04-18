# 1-mashq
nums = list(map(int, input().split()))
count = sum(1 for i in nums if i % 2 == 0)
print(count)
# 2-mashq
nums = list(map(int, input().split()))
count = sum(1 for i in nums if i % 2 != 0)
print(count)
# 3-mashq
nums = list(map(int, input().split()))
nums.sort()
print(nums)
# 4-mashq
nums = list(map(int, input().split()))
nums.sort(reverse=True)
print(nums)
# 5-mashq
nums = list(map(int, input().split()))
print(list(set(nums)))
