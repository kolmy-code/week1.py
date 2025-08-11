# 1. Program to create a list of integers and compute the sum
nums = input("Enter integers separated by spaces: ")
nums_list = [int(n) for n in nums.split()]
print("Sum of integers:", sum(nums_list))

print("\n---\n")

# 2. Tuple of favorite books and printing each one
books = ("The Hobbit", "1984", "To Kill a Mockingbird", "Pride and Prejudice", "Moby-Dick")
print("My favorite books:")
for book in books:
    print(book)

print("\n---\n")

# 3. Dictionary storing user info
person = {}
person["name"] = input("Enter your name: ")
person["age"] = int(input("Enter your age: "))
person["favorite_color"] = input("Enter your favorite color: ")
print("Person info:", person)

print("\n---\n")

# 4. Sets of integers and their intersection
set1 = set(map(int, input("Enter integers for set 1 (space separated): ").split()))
set2 = set(map(int, input("Enter integers for set 2 (space separated): ").split()))
common_set = set1 & set2
print("Common elements:", common_set)

print("\n---\n")

# 5. List comprehension for odd-length words
words = ["apple", "banana", "cherry", "date", "fig", "grape"]
odd_length_words = [word for word in words if len(word) % 2 != 0]
print("Words with odd number of characters:", odd_length_words)