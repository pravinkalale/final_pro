from django.shortcuts import render, HttpResponse, redirect
from . models import reg ,emp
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

def delete(request):
    id=request.GET["id"]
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

def login(request):
    return render(request, "login.html")

def logincheck(request):
    if request.method == "POST":
        em=request.POST["email"]
        ps=request.POST["password"]
        
        data =reg.objects.filter(email=em, password=ps)
        
        if data:
            request.session['username']=em   #session start
             
            return redirect("/dashboard")
        else:
            return HttpResponse("/login")
    else: 
        return HttpResponse("Something went wrong")
    
    
def dashboard(request):
    if request.session.get("username") is not None:
        email=request.session.get("username")
        data=reg.objects.filter(email=email)
    
        return render(request, "dashboard.html", {"data":data})
    else:
        return redirect("/login")
    
def logout(request):
    del request.session['username']    #session End
    return redirect("/login")

def add_cookie(request):
    msg=HttpResponse("Cookies Set")
    msg.set_cookie("shirt","Red")
    return msg

def view_cookie(request):
    s=request.COOKIES["shirt"]
    return HttpResponse("The color of shirt = "+s)

def fileupload(request):
    return render(request, 'fileupload.html')

def file_save(request):
    if request.method=="POST":
        em=request.POST["email"]
        ph=request.FILES["photo"]
        
        
        e=emp(email=em,photo=ph)
        e.save()
        
        return HttpResponse("Upload Successfully")
    else:
        return HttpResponse("somthing went wrong")
    
    

# def form_update(request):
#     if request.method=="POST":
#         id=request.POST["id"]
#         fn=request.POST["fullname"]
#         em=request.POST["email"]
#         ps=request.POST["password"]
#         cn=request.POST["contact"]
#         ct=request.POST["city"]
        
#         reg.objects.filter(id=id).update(fullname=fn,email=em,password=ps,contact=cn, city=ct)
#         return redirect("/viewdata")
#     else:
#         return HttpResponse("Error")