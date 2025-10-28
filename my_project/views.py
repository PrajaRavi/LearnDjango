from django.http import HttpResponse
from django.shortcuts import render
 
def Home(request):
  # return HttpResponse("Hello I am Ravi Prajapati and i am learning pyton from Apna collage")
  return render(request,'index.html')
def Contact(request):
  return HttpResponse("Hello I am Ravi Prajapati and i am learning pyton from Apna collage and i am contact page")
  
