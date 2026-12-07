class Solution:
    def reverseArray(self, arr):
        # code here
        start = 0
        end = len(arr)-1
        while start < end:
            temp = arr[end]
            arr[end] = arr[start]
            arr[start] = temp 
            start += 1 
            end -= 1
            
        return arr
        
        