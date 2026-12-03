import sys


def evens(n):
    for i in range(0, n + 1, 2):
        yield i

for num in evens(10):
    print(num)




odd = sum(x ** 2 for x in range(1, 11) if x % 2 != 0)
print(odd)





def my_chain(*iterables):
    for it in iterables:
        yield from it

print(list(my_chain([1, 2], (3, 4), "ab")))





nums_list = [x ** 2 for x in range(1, 100_001)]
nums_gen = (x ** 2 for x in range(1, 100_001))

print("List size:", sys.getsizeof(nums_list))
print("Generator size:", sys.getsizeof(nums_gen))
