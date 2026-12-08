# Question 1: Multiply all items in a list
numbers = [2, 3, 6]
product = 1
for number in numbers:
    product *= number
print("Question 1:", product)


# Question 2: Sort tuples by their last element
tuples_list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
tuples_list.sort(key=lambda item: item[-1])
print("Question 2:", tuples_list)


# Question 3: Combine dictionaries by adding values
d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}
combined = d1.copy()
for key, value in d2.items():
    combined[key] = combined.get(key, 0) + value
print("Question 3:", combined)


# Question 4: Create a dictionary of squares
n = int(input("Question 4 - Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    squares = {i: i * i for i in range(1, n + 1)}
    print("Question 4:", squares)


# Question 5: Sort tuples by their float element
items = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]
items.sort(key=lambda item: float(item[1]), reverse=True)
print("Question 5:", items)


# Question 6: Create, iterate, add, and remove set items
my_set = {0, 1, 2, 3, 4}
print("Question 6 - Original set:", my_set)
print("Set members:")
for item in sorted(my_set):
    print(item)
my_set.add(5)
print("After adding 5:", my_set)
my_set.discard(2)
print("After removing 2:", my_set)
