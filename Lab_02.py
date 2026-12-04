disk_size = 1.44
pages = 100
lines = 50
characters = 25
bytes_per_character = 4
disk_bytes = disk_size * 1024 * 1024
book_bytes = pages * lines * characters * bytes_per_character
books = int(disk_bytes // book_bytes)
print("Количество книг, помещающихся на дискету:", books)
