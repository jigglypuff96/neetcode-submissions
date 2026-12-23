# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return "N"
        res = []
        def dfs(root):
            nonlocal res
            if not root:
                res.append("N")
                return
            res.append(str(root.val))
            dfs(root.left)
            dfs(root.right)
        dfs(root)
        return ",".join(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        vals = data.split(",")
        print (vals)
        index = 0
        if len(vals) == 0 or vals[0] == "N":
            return None
        def dfs():
            nonlocal index
            if vals[index] == "N":
                index += 1
                return None
            node = TreeNode(int(vals[index]))
            index += 1
            node.left = dfs()
            node.right = dfs()
            return node
        return dfs()
            

            
                




