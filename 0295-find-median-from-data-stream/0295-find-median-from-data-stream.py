class MedianFinder:

    def __init__(self):
        self.minHeap = [] # upper half
        self.maxHeap = [] # lower half

    def addNum(self, num: int) -> None:
        if len(self.maxHeap) == 0 :
            heapq.heappush(self.maxHeap , -1 * num)
            return 
        
        heapq.heappush(self.maxHeap , -1 * num)

        largestMin = -1 * heapq.heappop(self.maxHeap)

        heapq.heappush(self.minHeap , largestMin)

        if len(self.minHeap) > len(self.maxHeap): 
           heapq.heappush(self.maxHeap,  -1 * heapq.heappop(self.minHeap) )
 
        

    def findMedian(self) -> float:
        if ( len(self.maxHeap) + len(self.minHeap) ) % 2 == 0 :
            return (-1 * self.maxHeap[0] + self.minHeap[0]) / 2
        return -1 * self.maxHeap[0]
        
# stream of data 
# two heaps -> minheap has the largest numbers , maxHeap contains the smallest number
# the question is how to forward small elements to maxHeap ?
"""
1. Insert the new element into MaxHeap (lower half).
2. Move the largest element from MaxHeap to MinHeap.
3. If MinHeap becomes larger than MaxHeap, move its smallest element back.

"""


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()