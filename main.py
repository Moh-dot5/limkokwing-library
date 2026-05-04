import asyncio
from typing import List, Dict

# List of books in library 
books: List[Dict] = [
    {"id": 1, "title": "Python Crash Course",    "author": "Eric Matthes",       "category": "Programming", "available": True},
    {"id": 2, "title": "Clean Code",             "author": "Robert Martin",      "category": "Programming", "available": True},
    {"id": 3, "title": "The Great Gatsby",        "author": "F. Scott Fitzgerald","category": "Fiction",     "available": True},
    {"id": 4, "title": "Atomic Habits",           "author": "James Clear",        "category": "Self-Help",   "available": False},
    {"id": 5, "title": "Introduction to Algebra", "author": "John Smith",         "category": "Mathematics", "available": True},
]

borrowed: List[Dict] = []

users: Dict[str, str] = {
    "U001": "Alice",
    "U002": "Bob",
    "U003": "Charlie",
}


# Endpoint 1: Search books 
async def get_books(title: str = "", author: str = "", category: str = "") -> List[Dict]:
    await asyncio.sleep(0.1)

    results: List[Dict] = []

    for book in books:
        if title and title.lower() not in book["title"].lower():
            continue
        if author and author.lower() not in book["author"].lower():
            continue
        if category and category.lower() not in book["category"].lower():
            continue
        results.append(book)

    return results


#  Endpoint 2: Borrow a book
async def borrow_book(user_id: str, book_id: int) -> str:
    await asyncio.sleep(0.1)

    if user_id not in users:
        return "Error: User not found."

    for book in books:
        if book["id"] == book_id:
            if not book["available"]:
                return f"Error: '{book['title']}' is not available."

            book["available"] = False

            record: Dict = {
                "borrow_id": len(borrowed) + 1,
                "user_id":   user_id,
                "book_id":   book_id,
                "returned":  False,
            }
            borrowed.append(record)

            return f"Success: '{book['title']}' borrowed by {users[user_id]}."

    return "Error: Book not found."


# Endpoint 3: Return a book
async def return_book(user_id: str, book_id: int) -> str:
    await asyncio.sleep(0.1)

    for record in borrowed:
        if record["user_id"] == user_id and record["book_id"] == book_id and not record["returned"]:
            record["returned"] = True

            for book in books:
                if book["id"] == book_id:
                    book["available"] = True
                    return f"Success: '{book['title']}' returned by {users[user_id]}."

    return "Error: No active borrow record found."


#  Endpoint 4: Check overdue books 
async def get_overdue_books() -> List[Dict]:
    await asyncio.sleep(0.1)

    overdue: List[Dict] = []

    for record in borrowed:
        if not record["returned"] and record.get("overdue") == True:
            overdue.append(record)

    return overdue


# Simulation: multiple users at the same time 
async def main() -> None:
    print("=" * 50)
    print("  LIMKOKWING LIBRARY SIMULATION")
    print("=" * 50)

    # 1. Three users search at the same time
    print("\n[1] Three users searching at the same time...\n")

    alice_results, bob_results, charlie_results = await asyncio.gather(
        get_books(category="Programming"),
        get_books(author="James"),
        get_books(title="Gatsby"),
    )

    print(f"  Alice found {len(alice_results)} Programming book(s):")
    for b in alice_results:
        print(f"    - {b['title']} | Available: {b['available']}")

    print(f"\n  Bob found {len(bob_results)} book(s) by James:")
    for b in bob_results:
        print(f"    - {b['title']} | Available: {b['available']}")

    print(f"\n  Charlie found {len(charlie_results)} book(s) titled Gatsby:")
    for b in charlie_results:
        print(f"    - {b['title']} | Available: {b['available']}")

    # 2. Two users borrow at the same time
    print("\n[2] Alice and Bob borrowing at the same time...\n")

    alice_borrow, bob_borrow = await asyncio.gather(
        borrow_book("U001", 1),
        borrow_book("U002", 2),
    )

    print(f"  Alice  → {alice_borrow}")
    print(f"  Bob    → {bob_borrow}")

    # 3. Charlie tries to borrow Alice's book
    print("\n[3] Charlie tries to borrow a book Alice already took...\n")

    charlie_borrow = await borrow_book("U003", 1)
    print(f"  Charlie → {charlie_borrow}")

    # 4. Alice returns her book
    print("\n[4] Alice returns her book...\n")

    alice_return = await return_book("U001", 1)
    print(f"  Alice → {alice_return}")

    # 5. Charlie tries again now that Alice returned it
    print("\n[5] Charlie tries again after Alice returned the book...\n")

    charlie_retry = await borrow_book("U003", 1)
    print(f"  Charlie → {charlie_retry}")

    print("\n" + "=" * 50)
    print("  SIMULATION COMPLETE")
    print("=" * 50)


#Run 
asyncio.run(main())