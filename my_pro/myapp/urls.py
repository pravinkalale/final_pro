from django.contrib import admin
from django.urls import path,include

from . import views 
urlpatterns = [
    path("",views.home, name="home"),
    path("about",views.about, name="about"),
    path("register",views.register, name="register"),
    path("formsave",views.formsave, name="formsave"),
    path("viewdata",views.viewdata, name="viewdata"),
    # path("delete/<int:id>",views.delete, name="delete"),   
    path("delete",views.delete, name="delete"), 
    path("update/<int:id>",views.update, name="update"),
    path("login",views.login, name="login"),
    path("logincheck", views.logincheck, name="logincheck"),
    path("dashboard", views.dashboard, name="dashboard"),
    path("logout", views.logout, name="logout"),
    path("add_cookie", views.add_cookie, name="add_cookie"),
    path("view_cookie",views.view_cookie, name="view_cookie"),
    path("fileupload", views.fileupload, name="fileuplaod"),
    path("file_save", views.file_save, name="file_save"),
]

