# A generator function that takes a large list and a batch size, and yields successive chunks of that list.
def chunk_generator(l, batch_size):
    index = 0
    while index < len(l):
        yield l[index : (index + batch_size)]
        index += batch_size

print(list(chunk_generator([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3)))
