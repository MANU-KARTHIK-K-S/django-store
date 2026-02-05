from django.shortcuts import render
from django.http import HttpResponse


def say_hello(request):
    return HttpResponse('Hello')


def mypage(request):

    x = 12
    y = x- 2
    x = y
    return render(request,'hello.html',{'name':'Apex'})
