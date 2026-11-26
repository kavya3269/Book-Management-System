from django.shortcuts import render, redirect
from userapp.models import Book
from django.contrib.auth import logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def admin_required(view_func):
    """Decorator: user must be authenticated AND is_staff."""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("/login/")
        if not request.user.is_staff:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper


@admin_required
def dashboard(request):
    total_books = Book.objects.count()
    total_categories = Book.objects.values("category").distinct().count()

    search = request.GET.get("search", "").strip()
    if search:
        recent_books = Book.objects.filter(title__icontains=search)[:5]
    else:
        recent_books = Book.objects.all()[:5]

    total_views = Book.objects.values_list("view_count", flat=True)
    total_views = sum(total_views)

    return render(request, "dashboard.html", {
        "total_books": total_books,
        "total_categories": total_categories,
        "total_views": total_views,
        "recent_books": recent_books,
        "search": search,
    })


@admin_required
def admin_books(request):
    search = request.GET.get("search", "").strip()
    if search:
        books = Book.objects.filter(title__icontains=search)
    else:
        books = Book.objects.all()
    return render(request, "admin_books.html", {"books": books, "search": search})


@admin_required
def add_book(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        author_name = request.POST.get("author_name", "").strip()
        description = request.POST.get("description", "").strip()
        category = request.POST.get("category", "").strip()
        rating = request.POST.get("rating", 0)
        image = request.FILES.get("image")
        pdf = request.FILES.get("pdf")

        if not title or not author_name or not image:
            messages.error(request, "Title, author name and cover image are required.")
            return redirect("add_book")

        Book.objects.create(
            title=title,
            author_name=author_name,
            description=description,
            category=category,
            rating=rating,
            image=image,
            pdf=pdf,
        )
        messages.success(request, f'"{title}" has been added successfully.')
        return redirect("/admin-panel/books/")

    return render(request, "add_book.html")


@admin_required
def delete_book(request, id):
    book = Book.objects.get(id=id)
    title = book.title
    book.delete()
    messages.success(request, f'"{title}" has been deleted.')
    return redirect("/admin-panel/books/")


@admin_required
def update_book(request, id):
    book = Book.objects.get(id=id)

    if request.method == "POST":
        book.title = request.POST.get("title", book.title).strip()
        book.author_name = request.POST.get("author_name", book.author_name).strip()
        book.description = request.POST.get("description", book.description).strip()
        book.category = request.POST.get("category", book.category).strip()
        book.rating = request.POST.get("rating", book.rating)

        if "image" in request.FILES:
            book.image = request.FILES["image"]

        if "pdf" in request.FILES:
            book.pdf = request.FILES["pdf"]

        book.save()
        messages.success(request, f'"{book.title}" has been updated successfully.')
        return redirect("/admin-panel/books/")

    return render(request, "update_book.html", {"book": book})


def logout_page(request):
    logout(request)
    return redirect("/login/")
