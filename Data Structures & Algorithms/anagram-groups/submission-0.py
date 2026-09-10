class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # initialize hashmap

        # for word in strs
            # initialize signature count for each word

            # for char in word
                # create signature count for each word

            # set key as signature count for each word as a tuple

            # if key not in hashmap
                # add key to map with value of empty list
            # else
                # append word to list of that key

        # return hashmap values as a list

        hashmap = {}

        for word in strs:
            count = [0] * 26

            for char in word:
                count[ord(char) - ord("a")] += 1

            key = tuple(count)

            if key not in hashmap:
                hashmap[key] = []
                
            hashmap[key].append(word)

        return list(hashmap.values())