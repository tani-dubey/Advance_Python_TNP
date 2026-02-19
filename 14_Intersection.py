def intersection(nums1, nums2):
        seen= set(nums1);inter=[]

        for num in nums2:
            if num in seen and num not in inter:
                inter.append(num)
        return inter
print(intersection([1,2,2,1],[2,2]))