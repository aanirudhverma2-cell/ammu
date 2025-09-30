def sort(nums):
    for i in range(len(nums)):            # use full range
        minpos = i
        for j in range(i, len(nums)):    # don't hard-code 6
            if nums[j] < nums[minpos]:
                minpos = j

        temp = nums[i]
        nums[i] = nums[minpos]
        nums[minpos] = temp

nums = [2, 8, 6, 9, 7, 5]
sort(nums)
print(nums) 
