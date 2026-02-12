from django.shortcuts import render, get_object_or_404, redirect
from .models import AntiqueExhibit
from .forms import AntiqueExhibitForm
from .unit_of_work import DjangoUnitOfWork
from django.contrib import messages
def exhibit_index(request):
    uow = DjangoUnitOfWork()
    exhibits = uow.exhibits.get_all()
    return render(request, 'antiques/exhibit_index.html', {'exhibits': exhibits})


from django.shortcuts import render, get_object_or_404, redirect
from .models import AntiqueExhibit, Collector
from .forms import AntiqueExhibitForm


def exhibit_create(request):
    if request.method == "POST":
        form = AntiqueExhibitForm(request.POST)
        if form.is_valid():  # Серверна валідація (ModelState.IsValid)
            exhibit = form.save(commit=False)
            c_name = form.cleaned_data['collector_name']

            collector_obj, created = Collector.objects.get_or_create(name=c_name)
            exhibit.collector = collector_obj
            exhibit.save()

            # Додаємо повідомлення (TempData["message"])
            messages.success(request, f"Експонат '{exhibit.title}' успішно додано!")
            return redirect('exhibit_index')
    else:
        form = AntiqueExhibitForm()
    return render(request, 'antiques/exhibit_form.html', {'form': form})

def exhibit_edit(request, pk):
    exhibit = get_object_or_404(AntiqueExhibit, pk=pk)
    if request.method == "POST":
        form = AntiqueExhibitForm(request.POST, instance=exhibit)
        if form.is_valid():
            exhibit = form.save(commit=False)
            c_name = form.cleaned_data['collector_name']

            collector_obj, created = Collector.objects.get_or_create(name=c_name)

            exhibit.collector = collector_obj
            exhibit.save()
            return redirect('exhibit_index')
    else:
        form = AntiqueExhibitForm(instance=exhibit)
    return render(request, 'antiques/exhibit_form.html', {'form': form, 'title': 'Редагувати експонат'})


def exhibit_delete(request, pk):
    exhibit = get_object_or_404(AntiqueExhibit, pk=pk)
    if request.method == "POST":
        exhibit.delete()
        return redirect('exhibit_index')
    return render(request, 'antiques/exhibit_confirm_delete.html', {'exhibit': exhibit})

def about(request):
    return render(request, 'antiques/about.html')