from django.http import HttpResponse

def index(request):
  return HttpResponse("Market Insight AI is running! Welcome to the field.")