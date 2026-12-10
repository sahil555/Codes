class findLongestConsecutive:
    # IN O(n^2)
    def using_nsquare(self,nums: list) -> int:
        
        if not nums:
            return 0

        result = 1

        for i in nums:
            
            consecutive = 1
            current = i

            if (current - 1) in nums:
                # If the previous number exists, skip this number to avoid duplicate counting
                continue

            while (current+1) in nums:
                consecutive += 1
                current += 1

            result = max(result, consecutive)

        return result

    def using_sorting(self,nums: list) -> int:

        if not nums:
            return 0
        
        nums.sort()
        
        result = 1
        consecutive = 1

        for i in range(len(nums)):

            if nums[i] == nums[i - 1]:
                # Duplicate value: keep current streak unchanged
                continue
            elif nums[i] == nums[i - 1] + 1:
                # Consecutive number: extend streak
                consecutive += 1
            else:
                # Gap found: reset streak
                consecutive = 1

            result = max(result, consecutive)
            
        return result

    def using_hashset(self,nums: list) -> int:

        if not nums:
            return 0

        nums_set = set(nums)
        results = 1

        for i in nums:
            consecutive = 1
            current = i

            if current - 1 in nums_set:
                # If the previous number exists, skip this number to avoid duplicate counting
                continue

            while current+1 in nums_set:
                consecutive += 1
                current += 1
            
            results = max(results, consecutive)

        return results


if __name__ == '__main__':

    instance = findLongestConsecutive()
    user_input = [
        [10,4,12,11,3,5,13,30],
        [],
        [7,7,8,8,6],
        [5],
        [-2,-1,0,1,-5],
        [1,3,5,7],
        [9,1,4,7,3,-1,0,5,8,-1,6],
        [0,0,0],
        [2,1],
        [19999,19998,19997,19996,19995,19994,19993,19992,19991,19990,19989,19988,19987,19986,19985,19984,19983,19982,19981,19980,19979,19978,19977,19976,19975,19974,19973,19972,19971,19970,19969,19968,19967,19966,19965,19964,19963,19962,19961,19960,19959,19958,19957,19956,19955,19954,19953,19952,19951,19950,19949,19948,19947,19946,19945,19944,19943,19942,19941,19940,19939,19938,19937,19936,19935,19934],
        [0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,66,68,70,72,74,76,78,80,82,84,86,88,90,92,94,96,98,100,102,104,106,108,110,112,114,116,118,120,122,124,126,128,130,132,134,136,138,140,142,144,146,148,150,152,154,156,158,160,162,164,166,168,170,172,174,176,178,180,182,184,186,188,190,192,194,196,198,200,202,204,206,208,210,212,214,216,218,220,222,224]
    ]

    for nums in user_input:
        print(f"Input: {nums}")
        print(f"Longest Consecutive Sequence (O(n^2)): {instance.using_nsquare(nums)}")
        # print(f"Longest Consecutive Sequence (Sorting): {instance.using_sorting(nums)}")
        # print(f"Longest Consecutive Sequence (HashSet): {instance.using_hashset(nums)}")

            

