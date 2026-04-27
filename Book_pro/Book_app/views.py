from django.shortcuts import render,redirect, get_object_or_404
from .models import Book
from .forms import BookForm
from django.http import HttpResponse

# Create your views here.
def create_Book(request):
    form = BookForm()
    template_name = 'Book_app/form.html'
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
           form.save()
           return redirect('show_Book_url')
    context = {'form' : form}
    return render(request,template_name, context)
    
def show_Book(request):
    Books = Book.objects.all()
    template_name = 'Book_app/show_Book.html'
    context = {'Books': Books}
    return render(request, template_name, context)

def info_Book(request, pk):
    template_name = 'Book_app/info.html'
    Books = get_object_or_404(Book, pk=pk)
    context = {'Book': Books}
    return render(request, template_name, context)


def update_Book(request, pk):
    template_name = 'Book_app/form.html'
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(instance=book)

    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            return redirect('show_Book_url')
   
    context = {'form': form}
    return render(request, template_name, context)


def delete_Book(request, pk):
    Books = get_object_or_404(Book, pk=pk)
    Books.delete()
    return redirect('show_Book_url')


def home (request):
    template_name = 'Book_app/home.html'
    return render(request,template_name)

