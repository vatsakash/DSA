class Solution:
    def largest(self, arr):
        # code here
        largestelement = arr[0]
        for i in range(1,len(arr)):
            if arr[i] > largestelement:
                largestelement = arr[i]
                
                
        return largestelement
