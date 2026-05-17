from django.http import HttpResponse

from django.shortcuts import render
from django.db.models import Q
from django.db.models import Count, Sum, Avg, Max, Min
from .models import Student , Student2
from .models import Book
from .models import Publisher , Flower
from django.shortcuts import render, redirect
from .forms import BookForm , StudentForm , Student2Form , FlowerForm
from .models import Book
def index2(request, val1=0):
    return HttpResponse("value1 = " + str(val1))

def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")

def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")

def aboutus(request):
    return render(request, "bookmodule/aboutus.html")

def html5_links(request):
    return render(request, "bookmodule/links.html")

def formatting(request):
    return render(request, 'bookmodule/formatting.html')

def listing(request):
    return render(request, "bookmodule/listing.html")

def tables(request):
    return render(request, "bookmodule/tables.html")
def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765, 'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]

def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')
def insert_books(request):

    mybook = Book(
        title='Continuous Delivery',
        author='J.Humble and D. Farley',
        price=120.00,
        edition=3
    )
    mybook.save()

    mybook = Book(
        title='Reversing: Secrets of Reverse Engineer',
        author='E. Eilam',
        price=97.00,
        edition=2
    )
    mybook.save()

    mybook = Book(
        title='The Hundred-Page Machine Learning Book',
        author='Andriy Burkov',
        price=100.00,
        edition=4
    )
    mybook.save()

    return HttpResponse("Data inserted successfully") 
def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')
    return render(request, 'bookmodule/bookList.html', {'books': mybooks})

def complex_query(request):
    mybooks = Book.objects.filter(author__isnull=False).filter(title__icontains='and').filter(edition__gte=2).exclude(price__lte=100)[:10]
    if len(mybooks) >= 1:
        return render(request, 'bookmodule/bookList.html', {'books': mybooks})
    else:
        return render(request, 'bookmodule/index.html')
def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains='qu') | Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) & (~Q(title__icontains='qu') | ~Q(author__icontains='qu'))
    )
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task4(request):
    books = Book.objects.all().order_by('title')
    return render(request, 'bookmodule/bookList.html', {'books': books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    return render(request, 'bookmodule/task5.html', {'stats': stats})

def lab8_task7(request):
    data = Student.objects.values('address__city').annotate(total_students=Count('id'))
    return render(request, 'bookmodule/task7.html', {'data': data})

def lab9_task1(request):
    books = Book.objects.all()

    total_quantity = 0
    for book in books:
        total_quantity += book.quantity

    for book in books:
        if total_quantity > 0:
            book.availability_percentage = round((book.quantity / total_quantity) * 100, 2)
        else:
            book.availability_percentage = 0

    return render(request, 'bookmodule/lab9_task1.html', {'books': books})

def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum('book__quantity')
    )

    return render(request, 'bookmodule/lab9_task2.html', {'publishers': publishers})

def lab9_task3(request):
    publishers = Publisher.objects.annotate(
        oldest_book=Min('book__pubdate')
    )

    return render(request, 'bookmodule/lab9_task3.html', {'publishers': publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(request, 'bookmodule/lab9_task4.html', {'publishers': publishers})

def lab9_task5(request):
    publishers = Publisher.objects.annotate(
        highly_rated_books=Count('book', filter=Q(book__rating__gte=7)),
        total_quantity=Sum('book__quantity')
    )

    return render(request, 'bookmodule/lab9_task5.html', {'publishers': publishers})

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        filtered_books_count=Count(
            'book',
            filter=Q(book__price__gt=50, book__quantity__lt=5, book__quantity__gte=1)
        )
    )

    return render(request, 'bookmodule/lab9_task6.html', {'publishers': publishers})

def lab9_part1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part1_listbooks.html', {'books': books})

def lab9_part1_addbook(request):
    publishers = Publisher.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        pubdate = request.POST.get('pubdate')
        rating = request.POST.get('rating')
        publisher_id = request.POST.get('publisher')

        publisher = Publisher.objects.get(id=publisher_id)

        book = Book.objects.create(
            title=title,
            price=float(price),
            quantity=int(quantity),
            pubdate=pubdate,
            rating=int(rating),
            publisher=publisher
        )

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/lab9_part1_addbook.html', {'publishers': publishers})

def lab9_part1_editbook(request, id):
    book = Book.objects.get(id=id)
    publishers = Publisher.objects.all()

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.price = float(request.POST.get('price'))
        book.quantity = int(request.POST.get('quantity'))
        book.pubdate = request.POST.get('pubdate')
        book.rating = int(request.POST.get('rating'))

        publisher_id = request.POST.get('publisher')
        book.publisher = Publisher.objects.get(id=publisher_id)

        book.save()

        return redirect('/books/lab9_part1/listbooks')

    return render(request, 'bookmodule/lab9_part1_editbook.html', {
        'book': book,
        'publishers': publishers
    })

def lab9_part1_deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part1/listbooks')

def lab9_part2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/lab9_part2_listbooks.html', {'books': books})


def lab9_part2_addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    else:
        form = BookForm()

    return render(request, 'bookmodule/lab9_part2_addbook.html', {'form': form})


def lab9_part2_editbook(request, id):
    book = Book.objects.get(id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('/books/lab9_part2/listbooks')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/lab9_part2_editbook.html', {'form': form})


def lab9_part2_deletebook(request, id):
    book = Book.objects.get(id=id)
    book.delete()
    return redirect('/books/lab9_part2/listbooks')



def lab11_task1_liststudents(request):
    students = Student.objects.all()
    return render(request, 'bookmodule/lab11_task1_liststudents.html', {'students': students})

def lab11_task1_addstudent(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/books/lab11_task1/liststudents')
    else:
        form = StudentForm()

    return render(request, 'bookmodule/lab11_task1_addstudent.html', {'form': form})


def lab11_task1_editstudent(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('/books/lab11_task1/liststudents')
    else:
        form = StudentForm(instance=student)

    return render(request, 'bookmodule/lab11_task1_editstudent.html', {'form': form})


def lab11_task1_deletestudent(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/books/lab11_task1/liststudents')

def lab11_task2_liststudents(request):
    students = Student2.objects.all()
    return render(request, 'bookmodule/lab11_task2_liststudents.html', {'students': students})

def lab11_task2_addstudent(request):
    if request.method == 'POST':
        form = Student2Form(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/books/lab11_task2/liststudents')
    else:
        form = Student2Form()

    return render(request, 'bookmodule/lab11_task2_addstudent.html', {'form': form})


def lab11_task2_editstudent(request, id):
    student = Student2.objects.get(id=id)

    if request.method == 'POST':
        form = Student2Form(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('/books/lab11_task2/liststudents')
    else:
        form = Student2Form(instance=student)

    return render(request, 'bookmodule/lab11_task2_editstudent.html', {'form': form})


def lab11_task2_deletestudent(request, id):
    student = Student2.objects.get(id=id)
    student.delete()
    return redirect('/books/lab11_task2/liststudents')

def lab11_task3_listflowers(request):
    flowers = Flower.objects.all()
    return render(request, 'bookmodule/lab11_task3_listflowers.html', {'flowers': flowers})


def lab11_task3_addflower(request):
    if request.method == 'POST':
        form = FlowerForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('/books/lab11_task3/listflowers')
    else:
        form = FlowerForm()

    return render(request, 'bookmodule/lab11_task3_addflower.html', {'form': form})


def lab11_task3_editflower(request, id):
    flower = Flower.objects.get(id=id)

    if request.method == 'POST':
        form = FlowerForm(request.POST, request.FILES, instance=flower)

        if form.is_valid():
            form.save()
            return redirect('/books/lab11_task3/listflowers')
    else:
        form = FlowerForm(instance=flower)

    return render(request, 'bookmodule/lab11_task3_editflower.html', {'form': form})


def lab11_task3_deleteflower(request, id):
    flower = Flower.objects.get(id=id)
    flower.delete()
    return redirect('/books/lab11_task3/listflowers')