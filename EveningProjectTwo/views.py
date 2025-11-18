from django.shortcuts import render

# function for launching home page

def home(request):
	return render (request, "index.html")

# function for launching about.html page

def about (request):
	return render (request, "about.html")

# function for launching register page

def register (request):
	return render (request, "register.html")

# function for launching login page

def login (request):
	return render (request, "login.html")	

# function for launching gallery page

def gallery (request):
	return render (request, "gallery.html")	