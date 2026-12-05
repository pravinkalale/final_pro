from django.shortcuts import render, HttpResponse, redirect
from . models import reg 
# Create your views here.

def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def register(request):
    return render(request,"reg.html")

def formsave(request):
    if request.method=="POST":
        fn=request.POST["fullname"]
        em=request.POST["email"]
        ps=request.POST["password"]
        cn=request.POST["contact"]
        ct=request.POST["city"]
        
        r=reg(fullname=fn,email=em,password=ps,contact=cn,city=ct)
        r.save()
        return HttpResponse("Registered successfully")
    else:
        return HttpResponse("Something went wrong")
    
def viewdata(request):
    data=reg.objects.all().order_by('-id')
    return render (request, 'viewdata.html',{'data':data})

def delete(request,id):
    reg.objects.filter(id=id).delete()
    
    return redirect("/viewdata")


def update(request,id):
    data = reg.objects.get(id=id)
    
    if request.method == "POST":
        data.fullname = request.POST.get('fullname')
        data.email = request.POST.get('email')
        data.password = request.POST.get('password')
        data.contact = request.POST.get("contact")
        data.city = request.POST.get("city")
        
        data.save()
        
        return redirect("/viewdata")
    
    return render(request, 'update.html', {'data':data})