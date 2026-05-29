class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Scan the array, sort the chars in each string and if the sorted is in map then att the string, if not then add the sort.
        myMap = {}

        for string in strs:
            key = "".join(sorted(string))
            if key in myMap:
                myMap[key].append(string)
            else:
                myMap[key] = [string]
            
        # I now must have scanned the array and I need to return the right side of the map
        return list(myMap.values())
        