from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Author

def books_index(request):
    books = Book.objects.all().order_by("id")
    return render(request, "books_index.html", {"books": books})

def add_book(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        desc  = request.POST.get("desc", "").strip()
        if title:
            Book.objects.create(title=title, desc=desc)
    return redirect("books_index")
    
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    #بستبعد المؤلفين المرتبطين بهاد الكتاب
    authors_to_add = Author.objects.exclude(
        id__in=book.authors.values_list("id", flat=True)
    ).order_by("id")
    return render(
        request, "book_detail.html",{"book": book, "authors_to_add": authors_to_add},)

def add_author_to_book(request, book_id):
    if request.method == "POST":
        book = get_object_or_404(Book, id=book_id)
        author_id = request.POST.get("author_id")
        if author_id:
            author = get_object_or_404(Author, id=author_id)
            book.authors.add(author)
    return redirect("book_detail", book_id=book_id)

# ========== Authors ==========
def authors_index(request):
    authors = Author.objects.all().order_by("id")
    return render(request, "authors_index.html", {"authors": authors})

def add_author(request):
    if request.method == "POST":
        first = request.POST.get("first_name", "").strip()
        last  = request.POST.get("last_name", "").strip()
        notes = request.POST.get("notes", "").strip()
        if first and last:
            Author.objects.create(first_name=first, last_name=last, notes=notes)
    return redirect("authors_index")

def author_detail(request, author_id):
    author = get_object_or_404(Author, id=author_id)

    books_to_add = Book.objects.exclude(
        id__in=author.books.values_list("id", flat=True)
    ).order_by("id")
    return render(
        request,
        "author_detail.html",
        {"author": author, "books_to_add": books_to_add},
    )

def add_book_to_author(request, author_id):
    if request.method == "POST":
        author = get_object_or_404(Author, id=author_id)
        book_id = request.POST.get("book_id")
        if book_id:
            book = get_object_or_404(Book, id=book_id)
            author.books.add(book)
    return redirect("author_detail", author_id=author_id)