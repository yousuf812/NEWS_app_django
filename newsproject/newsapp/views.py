from django.shortcuts import render
from newsapi import NewsApiClient

# Create your views here. 
def index(request):
    
    newsapi = NewsApiClient(api_key ='6fc6015e0d164f3484169101e905e478')
    top = newsapi.get_top_headlines(sources ='techcrunch')

    l = top['articles']
    desc =[]
    news =[]
    img =[]

    for i in range(len(l)):
        f = l[i]
        news.append(f['title'])
        desc.append(f['description'])
        img.append(f['urlToImage'])
    mylist = zip(news, desc, img)

    return render(request, 'index.html', context ={"mylist":mylist})

# Create your views here.
