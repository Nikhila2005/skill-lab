"""
 The "Streaming Max" Analytics (Deques/Monotonic Queue) 

 Problem: You are receiving a stream of server latency data. Given a window size K, 
calculate the maximum latency in every window. 

 Complexity Requirement: You must process each incoming data point in amortized 
O(1) time. 
"""

from collections import deque

class StreamingMax:
    def __init__(self, k):
        self.k = k
        self.deque = deque()  # store indices
        self.data = []

    def add(self, value):
        i = len(self.data)
        self.data.append(value)

        # Remove smaller elements
        while self.deque and self.data[self.deque[-1]] < value:
            self.deque.pop()

        self.deque.append(i)

        # Remove out-of-window elements
        if self.deque[0] <= i - self.k:
            self.deque.popleft()

        # Return max if window full
        if i >= self.k - 1:
            return self.data[self.deque[0]]
        return None


# Example
sm = StreamingMax(3)
stream = [1, 3, 2, 5, 4, 6]
for x in stream:
    print(sm.add(x))