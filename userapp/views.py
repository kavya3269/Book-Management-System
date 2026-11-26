from django.shortcuts import render, redirect
from .models import Book
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# ─── Home (guest + logged-in) ────────────────────────────────────────────────

def home(request):
    search = request.GET.get("search", "").strip()

    if request.user.is_authenticated:
        # Authenticated users see all books
        if search:
            books = Book.objects.filter(title__icontains=search)
        else:
            books = Book.objects.all()
        guest_mode = False
    else:
        # Guests see only first 10 books (no search bypass)
        if search:
            books = Book.objects.filter(title__icontains=search)[:10]
        else:
            books = Book.objects.all()[:10]
        guest_mode = True

    total_books = Book.objects.count()
    return render(request, "home.html", {
        "books": books,
        "guest_mode": guest_mode,
        "total_books": total_books,
        "search": search,
    })


# ─── Full library (login required) ───────────────────────────────────────────

@login_required(login_url="/login/")
def view_books(request):
    search = request.GET.get("search", "").strip()
    category = request.GET.get("category", "").strip()

    books = Book.objects.all()

    if search and category:
        books = books.filter(title__icontains=search, category=category)
    elif search:
        books = books.filter(title__icontains=search)
    elif category:
        books = books.filter(category=category)

    categories = Book.objects.values_list("category", flat=True).distinct().exclude(category__isnull=True).exclude(category__exact="")

    return render(request, "user_books.html", {
        "books": books,
        "categories": categories,
        "search": search,
        "selected_category": category,
    })


# ─── Book detail (login required for PDF) ────────────────────────────────────

def book_detail(request, id):
    book = Book.objects.get(id=id)
    # Increment view count
    book.view_count += 1
    book.save(update_fields=["view_count"])
    return render(request, "book_detail.html", {"book": book})


# ─── Login ────────────────────────────────────────────────────────────────────

def login_page(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect("/admin-panel/")
        return redirect("/books/")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not User.objects.filter(username=username).exists():
            messages.error(request, "No account found with that username.")
            return redirect("login")

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            if user.is_staff:
                return redirect("/admin-panel/")
            return redirect("/books/")
        else:
            messages.error(request, "Incorrect password. Please try again.")
            return redirect("login")

    return render(request, "login.html")


# ─── Register ─────────────────────────────────────────────────────────────────

def register_page(request):
    if request.user.is_authenticated:
        return redirect("/books/")

    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        # Validation
        if not first_name or not email or not password:
            messages.error(request, "All fields are required.")
            return redirect("register")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if len(password) < 8:
            messages.error(request, "Password must be at least 8 characters.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "An account with this email already exists.")
            return redirect("register")

        # Use email as username (unique)
        username = email
        if User.objects.filter(username=username).exists():
            messages.error(request, "An account with this email already exists.")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        login(request, user)
        messages.success(request, f"Welcome, {first_name}! Your account has been created.")
        return redirect("/books/")

    return render(request, "register.html")


# ─── Logout ───────────────────────────────────────────────────────────────────

def logout_user(request):
    logout(request)
    return redirect("/")
