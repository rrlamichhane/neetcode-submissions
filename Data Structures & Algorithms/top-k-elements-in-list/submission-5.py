class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_by_number = Counter(nums)

        buckets =[[] for _ in range(len(nums) + 1)]

        for number, freq in freq_by_number.items():
            buckets[freq].append(number)
        
        most_frequent_numbers = []

        for freq in range(len(nums), 0, -1):
            if not buckets[freq]:
                continue
            
            for number in buckets[freq]:
                most_frequent_numbers.append(number)

                if len(most_frequent_numbers) == k:
                    return most_frequent_numbers
        
        return most_frequent_numbers
        
        