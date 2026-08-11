"""Simple calculator REPL

Usage: run the file and type expressions like:
  2 + 3*4
  (1+2)/3
  pow(2,10) or 2**10
Available functions: abs, round, pow
Ctrl-C or Ctrl-D to exit.
"""
import ast
import operator as op
import math

# supported operators
_OPERATORS = {
	ast.Add: op.add,
	ast.Sub: op.sub,
	ast.Mult: op.mul,
	ast.Div: op.truediv,
	ast.FloorDiv: op.floordiv,
	ast.Mod: op.mod,
	ast.Pow: op.pow,
	ast.USub: op.neg,
	ast.UAdd: op.pos,
}

_ALLOWED_FUNCS = {
	'abs': abs,
	'round': round,
	'pow': pow,
	'sqrt': math.sqrt,
	'sin': math.sin,
	'cos': math.cos,
	'tan': math.tan,
}


def eval_expr(expr: str):
	"""Evaluate arithmetic expression safely using ast."""
	node = ast.parse(expr, mode='eval')

	def _eval(n):
		if isinstance(n, ast.Expression):
			return _eval(n.body)
		if isinstance(n, ast.Num):
			return n.n
		if isinstance(n, ast.Constant):
			if isinstance(n.value, (int, float)):
				return n.value
			raise ValueError('Unsupported constant')
		if isinstance(n, ast.BinOp):
			left = _eval(n.left)
			right = _eval(n.right)
			op_type = type(n.op)
			if op_type in _OPERATORS:
				return _OPERATORS[op_type](left, right)
		if isinstance(n, ast.UnaryOp):
			operand = _eval(n.operand)
			op_type = type(n.op)
			if op_type in _OPERATORS:
				return _OPERATORS[op_type](operand)
		if isinstance(n, ast.Call):
			if isinstance(n.func, ast.Name):
				fname = n.func.id
				if fname in _ALLOWED_FUNCS:
					args = [_eval(a) for a in n.args]
					return _ALLOWED_FUNCS[fname](*args)
		if isinstance(n, ast.Name):
			# allow math constants
			if n.id == 'pi':
				return math.pi
			if n.id == 'e':
				return math.e
		raise ValueError('Unsupported expression')

	return _eval(node)


def repl():
	try:
		while True:
			try:
				s = input('calc> ').strip()
			except EOFError:
				print()
				break
			if not s:
				continue
			if s in ('quit', 'exit'):
				break
			try:
				result = eval_expr(s)
			except Exception as e:
				print('Error:', e)
			else:
				print(result)
	except KeyboardInterrupt:
		print()


if __name__ == '__main__':
	repl()

