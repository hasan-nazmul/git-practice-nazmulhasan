"""Sample Python program for demonstrations."""

from dataclasses import dataclass


def add(a: int, b: int) -> int:
	return a + b


def subtract(a: int, b: int) -> int:
	return a - b


def multiply(a: int, b: int) -> int:
	return a * b


def divide(a: int, b: int) -> float:
	if b == 0:
		raise ValueError("division by zero")
	return a / b


def power(a: int, b: int) -> int:
	return a**b


def greet(name: str) -> str:
	return f"Hello, {name}!"


def is_even(value: int) -> bool:
	return value % 2 == 0


def squares(limit: int) -> list[int]:
	return [n * n for n in range(limit)]


def evens(values: list[int]) -> list[int]:
	return [value for value in values if is_even(value)]


def factorial(value: int) -> int:
	result = 1
	for number in range(2, value + 1):
		result *= number
	return result


def fibonacci(count: int) -> list[int]:
	sequence = [0, 1]
	while len(sequence) < count:
		sequence.append(sequence[-1] + sequence[-2])
	return sequence[:count]


@dataclass
class Task:
	title: str
	done: bool = False

	def mark_done(self) -> None:
		self.done = True


class Calculator:
	def __init__(self) -> None:
		self.history: list[str] = []

	def record(self, expression: str, result: object) -> None:
		self.history.append(f"{expression} = {result}")

	def show_history(self) -> None:
		for item in self.history:
			print(item)


class TaskManager:
	def __init__(self) -> None:
		self.tasks: list[Task] = []

	def add_task(self, title: str) -> None:
		self.tasks.append(Task(title))

	def complete_all(self) -> None:
		for task in self.tasks:
			task.mark_done()

	def summary(self) -> str:
		done_count = sum(1 for task in self.tasks if task.done)
		return f"{done_count}/{len(self.tasks)} tasks done"


def print_numbers(limit: int) -> None:
	for number in range(1, limit + 1):
		print(number)


def build_demo_tasks() -> TaskManager:
	manager = TaskManager()
	manager.add_task("Write code")
	manager.add_task("Review code")
	manager.add_task("Test code")
	manager.add_task("Commit code")
	return manager


def main() -> None:
	calc = Calculator()
	manager = build_demo_tasks()
	result1 = add(5, 3)
	result2 = subtract(10, 4)
	result3 = multiply(6, 7)
	result4 = divide(20, 5)
	result5 = power(2, 8)
	calc.record("5 + 3", result1)
	calc.record("10 - 4", result2)
	calc.record("6 * 7", result3)
	calc.record("20 / 5", result4)
	calc.record("2 ** 8", result5)
	print(greet("World"))
	print(evens([1, 2, 3, 4, 5, 6, 7, 8]))
	print(squares(6))
	print(factorial(5))
	print(fibonacci(10))
	print_numbers(5)
	manager.complete_all()
	print(manager.summary())
	calc.show_history()


if __name__ == "__main__":
	main()
