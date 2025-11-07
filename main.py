from binary_expression_tree import BinaryExpressionTree

def main():
    print("----- Binary Expression Tree -----")
    expressions = [
        "5 3 +",
        "8 2 - 3 +",
        "5 3 8 * +",
        "6 2 / 3 +",
        "5 8 + 3 -",
        "5 3 + 8 *",
        "8 2 3 * + 6 -",
        "5 3 8 * + 2 /",
        "8 2 + 3 6 * -",
        "5 3 + 8 2 / -"
    ]

    for expr in expressions:
        tree = BinaryExpressionTree()
        tree.build_tree(expr)
        print(f"Infix Expression: {tree.inorder()}")
        print(f"Postfix Expression: {tree.postorder()}")
        print(f"Evaluated Result: {tree.evaluate()}")
        print()

if __name__ == "__main__":
    main()