from django.shortcuts import render, redirect
from .forms import UserForm, SPECS

# первоначальные данные
employees = [
    {'number': '00001',
    'email': 'subbotin@gmail.com',
    'fio': 'Субботин Александр Сергеевич',
    'phone': '8(977)594-20-34',
    'spec': 'Программист',}
]

def index(request):
    return render(request, 'index.html', {'employees': employees})


def order(request):
    return render(request, 'order.html')


def adding(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            number = form.cleaned_data['number']
            email = form.cleaned_data['email']
            fio = form.cleaned_data['fio']
            phone = form.cleaned_data['phone']
            spec = int(form.cleaned_data['spec'])
            spec = dict(SPECS)[spec] # превращаем список SPECS в словарь
            # и получаем название специальности
            employees.append({
                'number': number,
                'email': email,
                'fio': fio,
                'phone': phone,
                'spec': spec,
            })
            return redirect('/')
        # ошибки в данных
        else:
            return render(request, 'adding.html', {'form': form})
        # заход на adding без попытки добавления данных
    else:
        form = UserForm()
        return render(request, 'adding.html', {'form': form})
 