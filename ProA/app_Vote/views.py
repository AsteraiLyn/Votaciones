from django.http import HttpResponse
from django.db import connection
from django.shortcuts import render
import sqlite3
# Create your views here.

def index(request):
    f = open("app_Vote/Templates/app_Vote/Index.html")
    response = HttpResponse(f.read())
    f.close()
    return response
def Juan(request):
    return HttpResponse("<html><p style ='color: Green; font-size: larger'> ¡Juan <span style='font-size:'> Lucero!</span></p></html>")
def Vane(request):
    return HttpResponse("<html><p style = 'color: Blue; font-size: xx-large'> Bernabé </p> <p style = 'font-size: xx-large'> </p></hmtl>")
def Ignacio(request):
    return HttpResponse("<html><p style = 'color: red; font-size: xx-large'> Ignacio </p> <p style = 'color: black;'> Salas </p>")
def Aldy(request):
    return HttpResponse("<html><p style = 'color: blue; font-size: xx-large'> Aldy </p> <p style = 'color: black;'> pppp </p>")
