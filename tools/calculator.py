import ast
import operator


# Supported mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}


def evaluate_expression(node):
    """Safely evaluate supported mathematical expressions."""

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        raise ValueError("Only numeric values are allowed.")

    if isinstance(node, ast.BinOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported mathematical operation.")

        left = evaluate_expression(node.left)
        right = evaluate_expression(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 10:
            raise ValueError("Exponent is too large.")

        return operation(left, right)

    if isinstance(node, ast.UnaryOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported unary operation.")

        return operation(evaluate_expression(node.operand))

    raise ValueError("Invalid mathematical expression.")


def calculate(expression: str):
    """
    Calculate a mathematical expression safely.

    Supports addition, subtraction, multiplication,
    division, floor division, modulo, and powers.
    """

    if not expression or not expression.strip():
        return {
            "success": False,
            "expression": expression,
            "error": "Expression cannot be empty."
        }

    try:
        if len(expression) > 100:
            raise ValueError("Expression is too long.")

        tree = ast.parse(expression, mode="eval")

        result = evaluate_expression(tree.body)

        if isinstance(result, float):
            if not float("-inf") < result < float("inf"):
                raise ValueError("Result is not finite.")

        return {
            "success": True,
            "expression": expression,
            "result": result
        }

    except ZeroDivisionError:
        return {
            "success": False,
            "expression": expression,
            "error": "Division by zero is not allowed."
        }

    except (ValueError, SyntaxError, OverflowError) as error:
        return {
            "success": False,
            "expression": expression,
            "error": str(error)
        }


if __name__ == "__main__":
    import json

    print("Testing Enterprise Calculator")
    print("=" * 45)

    test_expression = "250 * 4 + 150"

    output = calculate(test_expression)

    print(json.dumps(output, indent=4))