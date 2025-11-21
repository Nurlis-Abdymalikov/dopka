def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):

        need = target - num

        if need in seen:
            return [i, seen[need]]

        seen[num] = i


    return []

aa = two_sum([1,4,80,7],8)
print(aa)

# v = [1,12,33,5,86,79,0]
# print(dict(enumerate(v)))
