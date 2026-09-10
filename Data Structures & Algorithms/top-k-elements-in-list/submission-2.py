class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # initialize hashmap
        # initialize results list

        # for num in nums:
            # store num in hashmap, num -> count

        # for i in range(k):
            # append max(hashmap) to results list
            # remove that max(hashmap) from hashmap
                
        #return results list

        hashmap = {}
        results = []

        for num in nums:
            if num not in hashmap:
                hashmap[num] = 1
            else:
                hashmap[num] += 1
        
        for i in range(k):
            freq = max(hashmap, key=hashmap.get)
            results.append(freq)
            del hashmap[freq]

        return results
