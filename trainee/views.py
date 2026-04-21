from django.shortcuts import render,redirect
from .models import Trainee
from  django.views.generic import UpdateView
from django.urls import reverse_lazy
from django.views.generic import DeleteView


# Create your views here.
def trainee_list(request):
    trainees=Trainee.objects.all();
    return render(request,'trainee/list.html',{'trainees':trainees})


def  add_trainee(request):
    if request.method=='POST':
        name=request.POST['name']
        email=request.POST['email']
        age=request.POST['age']
        Trainee.objects.create(name=name,email=email,age=age)
        return redirect('trainee_list')
    return render(request, 'trainee/add.html')

def trainee_detail(request, id):
    t = Trainee.objects.get(id=id)
    return render(request, 'trainee/detail.html', {'t': t})

class TraineeUpdateView(UpdateView):
    model=Trainee
    template_name = 'trainee/update.html' 
    fields=['name','email','age']
    success_url=reverse_lazy('trainee_list')

class TraineeDeleteView(DeleteView):
    model = Trainee
    template_name = 'trainee/delete.html'
    success_url = reverse_lazy('trainee_list')