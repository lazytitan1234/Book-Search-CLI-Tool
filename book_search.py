books = [
    'Clean Code',
    'The Pragmatic Programmer',
    'Introduction to Algorithms',
    'Design Patterns',
    'The Clean Coder'
]

query = input('Search books: ').lower()
results = [book for book in books if query in book.lower()]

if results:
    print('Top results:')
    for book in results:
        print(f'- {book}')
else:
    print('No books found.')