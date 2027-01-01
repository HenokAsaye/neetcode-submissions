class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return
        dummy = self.invertTree(root.left)
        root.left = self.invertTree(root.right)
        root.right =dummy
        return root


        