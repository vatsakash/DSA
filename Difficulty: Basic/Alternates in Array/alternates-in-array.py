class Solution:
    def getAlternates(self, arr):
        newarr = []
        for i in range(0,len(arr),2):
            newarr.append(arr[i])
            
        return newarr
            