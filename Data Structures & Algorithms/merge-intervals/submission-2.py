class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        


        intervals.sort() 

        merged = [intervals[0]]
        last_end = merged[-1][1]

        for start, end in intervals[1:]: 
            if start <= last_end: 
                merged[-1][1] = max(last_end, end)
                last_end = max(last_end, end)
            else: 
                merged.append([start, end])
                last_end = end 
        
        return merged