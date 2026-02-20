"""
The "Optimal Resource Allocation" (Bitmask DP) 
○ Problem: You have N tasks and N workers (where N < 20). Each worker has a specific 
cost for each task. Assign exactly one worker to each task such that the total cost is 
minimized. 
○ Complexity Requirement: Improve upon the O(N!) brute force to O(2^N . N^2) using 
state compression.
"""
class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr)
        self.tree = [0] * (4 * self.n)
        self.build(arr, 0, 0, self.n - 1)

    def build(self, arr, node, start, end):
        if start == end:
            self.tree[node] = arr[start]
            return

        mid = (start + end) // 2
        self.build(arr, 2*node+1, start, mid)
        self.build(arr, 2*node+2, mid+1, end)

        self.tree[node] = max(self.tree[2*node+1], self.tree[2*node+2])

    def update(self, idx, val, node=0, start=0, end=None):
        if end is None:
            end = self.n - 1

        if start == end:
            self.tree[node] = val
            return

        mid = (start + end) // 2
        if idx <= mid:
            self.update(idx, val, 2*node+1, start, mid)
        else:
            self.update(idx, val, 2*node+2, mid+1, end)

        self.tree[node] = max(self.tree[2*node+1], self.tree[2*node+2])

    def queryMax(self, L, R, node=0, start=0, end=None):
        if end is None:
            end = self.n - 1

        if R < start or end < L:
            return float("-inf")

        if L <= start and end <= R:
            return self.tree[node]

        mid = (start + end) // 2
        return max(
            self.queryMax(L, R, 2*node+1, start, mid),
            self.queryMax(L, R, 2*node+2, mid+1, end)
        )


# Example
arr = [10, 20, 15, 30, 40]
st = SegmentTree(arr)

print(st.queryMax(1, 3))
st.update(2, 50)
print(st.queryMax(1, 3))