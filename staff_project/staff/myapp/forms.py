from django import forms

SPECS = ((1, 'Программист'), (2, 'Сис-админ'), (3, 'Глава IT-отдела'))

class UserForm(forms.Form):
    number = forms.CharField(label='Таб. Номер', initial="0000")
    email = forms.EmailField(label='Почта', widget=forms.TextInput(attrs={'placeholder': 'dmit@gmail.com'}))
    fio = forms.CharField(label='ФИО', widget=forms.TextInput(attrs={'placeholder': 'Дмитриев Дмитрий Дмитриевич'}))
    phone = forms.CharField(label='Телефон', widget=forms.TextInput(attrs={'placeholder': '89054325517'}))
    spec = forms.ChoiceField(label='Должность', choices=SPECS)