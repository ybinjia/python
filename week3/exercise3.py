
book_collection = []

error_message = "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."

while True:

    # Input
    user_command = input("Input command (ADD title, author / REMOVE title / SEARCH title): ").strip()

    if user_command.upper() == "EXIT":
        break

    parts = user_command.split(" ", 1)

    if len(parts) >= 2:
        action = parts[0].upper()
        content = parts[1].strip()

        # Check empty content
        if not content:
            print(error_message)
            continue

        # Add
        if action == "ADD":
            title_author = content.split(",", 1)

            if len(title_author) >= 2:
                title = title_author[0].strip()
                author = title_author[1].strip()

                if not title or not author:
                    print(error_message)
                    continue

                new_book = {"title": title, "author": author}

                if new_book in book_collection:
                    print("Book already exists")
                else:
                    book_collection.append(new_book)
                    print(f"Added book: {title} by {author}")
            else:
                print(error_message)

        # Remove
        elif action == "REMOVE":
            title = content.strip()

            exists = any(book["title"].lower() == title.lower() for book in book_collection)

            if exists:
                target_book = next(b for b in book_collection if b["title"].lower() == title.lower())
                book_collection.remove(target_book)
                print(f"Removed book: {title}")
            else:
                print("Book not found")

        # Search
        elif action == "SEARCH":
            title = content.strip()

            exists = any(book["title"].lower() == title.lower() for book in book_collection)

            if exists:
                target_book = next(b for b in book_collection if b["title"].lower() == title.lower())
                print(f"Book found: {target_book['title']} by {target_book['author']}")
            else:
                print("Book not found")

        else:
            print(error_message)

    else:
        print(error_message)
