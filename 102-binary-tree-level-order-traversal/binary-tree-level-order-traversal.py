class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        if root is None:
            return []

        queue = [root]
        result = []
        front = 0

        while front < len(queue):

            size = len(queue) - front
            level = []

            for i in range(size):

                node = queue[front]
                front += 1

                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level)

        return result