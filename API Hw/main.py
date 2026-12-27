import json
import requests
from pydantic import BaseModel, ValidationError


class BookIn(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    pages: int
    price: float
    in_stock: bool


class Book(BookIn):
    id: str


class BookAPI:
    def __init__(self, base_url: str, timeout: float = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def upload_books(self, books: list[BookIn]) -> list[Book]:
        uploaded: list[Book] = []
        failed = 0

        for i, book in enumerate(books, start=1):
            try:
                response = requests.post(
                    f"{self.base_url}/books",
                    json=book.model_dump(),
                    timeout=self.timeout,
                )
                response.raise_for_status()
                created = Book.model_validate(response.json())
                uploaded.append(created)
                print(f"აიტვირთა: {i} - {created.title} (id={created.id})")
            except (
                requests.exceptions.HTTPError,
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError,
            ) as e:
                failed += 1
                print(f"ვერ აიტვირთა: {i} - {book.title} | შეცდომა: {e}")

        print(f"სულ აიტვირთა: {len(uploaded)}, ვერ აიტვირთა: {failed}")
        return uploaded

    def get_books(self) -> list[Book]:
        response = requests.get(f"{self.base_url}/books", timeout=self.timeout)
        response.raise_for_status()
        return [Book.model_validate(item) for item in response.json()]

    def get_book(self, book_id) -> Book | None:
        try:
            response = requests.get(
                f"{self.base_url}/books/{book_id}",
                timeout=self.timeout,
            )
            response.raise_for_status()
            return Book.model_validate(response.json())
        except requests.exceptions.HTTPError as e:
            print(e)
            return None

    def get_books_page(self, page: int, limit: int) -> list[Book]:
        try:
            response = requests.get(
                f"{self.base_url}/books",
                params={"page": page, "limit": limit},
                timeout=self.timeout,
            )
            response.raise_for_status()
            return [Book.model_validate(item) for item in response.json()]
        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                print(e)
                return []
            raise

    def find_by_genre(self, genre: str) -> list[Book]:
        try:
            response = requests.get(
                f"{self.base_url}/books",
                params={"genre": genre},
                timeout=self.timeout,
            )
            response.raise_for_status()
            return [Book.model_validate(item) for item in response.json()]
        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                print(e)
                return []
            raise

    def update_book(self, book_id, data: dict) -> Book | None:
        try:
            response = requests.put(
                f"{self.base_url}/books/{book_id}",
                json=data,
                timeout=self.timeout,
            )
            response.raise_for_status()
            return Book.model_validate(response.json())
        except (
            requests.exceptions.HTTPError,
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError,
        ) as e:
            print(e)
            return None

    def delete_book(self, book_id) -> bool:
        try:
            response = requests.delete(
                f"{self.base_url}/books/{book_id}",
                timeout=self.timeout,
            )
            response.raise_for_status()
            return True
        except requests.exceptions.HTTPError as e:
            print(f"შეცდომა: {e}")
            return False
        except requests.exceptions.Timeout as e:
            print(f"დროის ლიმიტი ამოიწურა: {e}")
            return False
        except requests.exceptions.ConnectionError as e:
            print(f"კავშირის შეცდომა: {e}")
            return False


if __name__ == "__main__":
    BASE_URL = "https://<თქვენი-პროექტი>.mockapi.io/api/v1"

    # 1. books.json-ის წაკითხვა და ვალიდაცია
    with open("books.json", "r", encoding="utf-8") as f:
        raw_books = json.load(f)

    print(f"წიგნების რაოდენობა: {len(raw_books)}")
    for i, item in enumerate(raw_books[:3], start=1):
        print(f"{i}. {item['title']}")

    valid_books: list[BookIn] = []
    for i, item in enumerate(raw_books, start=1):
        try:
            valid_books.append(BookIn.model_validate(item))
        except ValidationError as e:
            print(f"არასწორი ჩანაწერი #{i}: {item} | {e}")

    print(f"ვალიდაცია წარმატებულია: {len(valid_books)} ჩანაწერი")

    # 2. POST: ყველა წიგნის ატვირთვა
    api = BookAPI(BASE_URL)
    api.upload_books(valid_books)

    # 3. GET: წიგნების წაკითხვა
    books = api.get_books()
    print(f"წიგნების რაოდენობა: {len(books)}")
    for b in books[:5]:
        print(b.title)

    print(api.get_book(7))
    print(api.get_book(9999))

    # 4. გვერდებად დაყოფა და ძებნა ჟანრით
    for book in api.get_books_page(page=1, limit=3):
        print(book.id, book.title)

    for book in api.get_books_page(page=2, limit=3):
        print(book.id, book.title)

    print([book.title for book in api.find_by_genre("fantasy")])
    print(api.find_by_genre("არარსებული ჟანრი"))

    # 5. PUT: წიგნების განახლება
    book = api.update_book(7, {"price": 10.00})
    print(book)
    updated_7 = api.get_book(7)
    if updated_7:
        print(updated_7.price)

    print(api.update_book(9999, {"price": 10}))

    discounted_count = 0
    for b in api.get_books():
        if b.year < 1950:
            new_price = round(b.price * 0.8, 2)
            if api.update_book(b.id, {"price": new_price}):
                discounted_count += 1
    print(f"ფასდაკლება გავრცელდა: {discounted_count} წიგნზე")

    # 6. DELETE: წიგნების წაშლა
    print(api.delete_book(1))
    print(api.get_book(1))
    print(api.delete_book(9999))

    deleted_out_of_stock = 0
    for b in api.get_books():
        if not b.in_stock:
            if api.delete_book(b.id):
                deleted_out_of_stock += 1

    print(f"წაიშალა მარაგში არმყოფი წიგნები: {deleted_out_of_stock}")
    remaining = api.get_books()
    print(f"კატალოგში დარჩა: {len(remaining)} წიგნი")
