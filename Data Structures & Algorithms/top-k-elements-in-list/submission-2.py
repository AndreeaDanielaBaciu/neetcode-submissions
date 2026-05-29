class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        myMap = {}
        # Scan the array and count how many times a integer is in the array
        # At the end look in the map and if the value is k then return the key

        for num in nums:
            if num not in myMap:
                myMap[num] = 1
            else:
                myMap[num]+=1

        sorted_items = sorted(myMap.items(), key=lambda item:item[1], reverse=True)
        result = []
        for num, freq in sorted_items[:k]:
            result.append(num)

        return result
            
        