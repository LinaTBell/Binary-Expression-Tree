from stack import Stack
import re

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinaryExpressionTree:
    def __init__(self):
        self.root = None

    def build_tree(self, postfix: str):
        stack = Stack()
        tokens = re.findall(r'\d+\.?\d*|[+\-*/]', postfix.strip())

        for token in tokens:
            if re.match(r'^\d+\.?\d*$', token):
                node = TreeNode(token)
                stack.push(node)
            elif token in '+-*/':
                if stack.is_empty():
                    raise ValueError("Invalid postfix: not enough operands")
                node = TreeNode(token)
                node.right = stack.pop()
                if stack.is_empty():
                    raise ValueError("Invalid postfix: not enough operands")
                node.left = stack.pop()
                stack.push(node)
            else:
                raise ValueError(f"Unsupported token: {token}")

        if stack.is_empty():
            raise ValueError("Empty expression")
        self.root = stack.pop()
        if not stack.is_empty():
            raise ValueError("Too many operands")

    def _inorder(self, node, result):
        if node is None:
            return
        need_parens = node.left is not None or node.right is not None
        if need_parens:
            result.append('(')
        self._inorder(node.left, result)
        result.append(node.value)
        self._inorder(node.right, result)
        if need_parens:
            result.append(')')

    def inorder(self) -> str:
        result = []
        self._inorder(self.root, result)
        expr = ' '.join(result)
        expr = expr.replace('( ', '(').replace(' )', ')')
        return expr.strip()

    def _postorder(self, node, result):
        if node is None:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.value)

    def postorder(self) -> str:
        result = []
        self._postorder(self.root, result)
        return ' '.join(result)

    def _evaluate(self, node):
        if node is None:
            return 0.0
        if node.left is None and node.right is None:
            return float(node.value)
        left = self._evaluate(node.left)
        right = self._evaluate(node.right)
        op = node.value
        if op == '+': return left + right
        if op == '-': return left - right
        if op == '*': return left * right
        if op == '/':
            if right == 0:
                raise ZeroDivisionError("Division by zero")
            return left / right
        raise ValueError(f"Unknown operator: {op}")

    def evaluate(self) -> float:
        if not self.root:
            return 0.0
        return self._evaluate(self.root)