# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Stack stores: (node, lower_bound, upper_bound)
        stack = [(root, float("-inf"), float("inf"))]
        
        while stack:
            node, low, high = stack.pop()
            
            # Check current node against its allowed range
            if not (low < node.val < high):
                return False
            
            # Right child must be > node.val
            if node.right:
                stack.append((node.right, node.val, high))
            # Left child must be < node.val
            if node.left:
                stack.append((node.left, low, node.val))

        return True
