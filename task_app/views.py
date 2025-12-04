from django.shortcuts import render,get_object_or_404,redirect

# Create your views here.

from django.views.generic import View,UpdateView
from task_app.forms import TaskForm

from task_app.models import Task
from django.urls import reverse_lazy
from django.db.models import Q

class AddTaskView(View):

    def get(self,request):
        form=TaskForm()
        return render(request,"Task_add.html",{"form":form})
    
    def post(self,request):

        form= TaskForm(request.POST)
        if form.is_valid():

            task=form.save(commit=False)
            task.user=request.user
            task.save()
            return redirect("home")
        return render(request,"Task_add.html",{"form":form})
            
class TasklistView(View):
    def get(self,request):
        
        tasks=Task.objects.filter(user=request.user)
        return render (request,"Task_list.html",{"tasks":tasks})
    

class TaskupdateView(UpdateView):

    model=Task
    form_class=TaskForm
    template_name='task_update.html'
    success_url=reverse_lazy("home")
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

class TaskdeleteView(View):
    def get(self,request,**kwargs):
        id = kwargs.get("pk")
        task=get_object_or_404(Task,id=id,user=request.user)
        task.delete()
        return redirect("home")
    
class TaskBaseView(View):
    def get (self,request):
        tasks=Task.objects.filter(user=request.user)
        total_task=tasks.count()

        return render(request,"home.html",{"task":tasks,"total_task":total_task})
        
class TaskSearchView(View):
    template_name="Task_search.html"

    def get(self,request):

        query=request.GET.get("q","")

        tasks=Task.objects.filter(user=self.request.user)

        if query:

            tasks=tasks.filter(Q(task_name__icontains=query) | Q(priority__icontains=query))

            return render(request,self.template_name,{"tasks:tasks"})



class TaskCompleteView(View):

    def get (self,request,**kwargs):

        id=kwargs.get("pk")

        task=get_object_or_404(Task,id=id,user=request.user)

        task.is_completed=True

        task.save()

        return redirect("home")



        