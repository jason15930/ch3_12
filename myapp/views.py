from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import *
from django.forms.models import model_to_dict
# Create your views here.

def test(request):

    datas = students.objects.all()
    for data in datas:
        print(model_to_dict(data))

    return HttpResponse('''
    <style>
    @keyframes myani {
        0%{color: red;}
        16.66%{color: orange;}
        33.33%{color: yellow;}
        50%{color: green;}
        66.66%{color: aqua;}
        83.33%{color: blue;}
        100%{color: purple;}
    }
    .hello{
        height: 80px;
        width: 80px;
        margin-top: 5px;
        font-size: 32px;
        font-weight: bold;
        /*position: relative;*/
        animation: myani 3.5s ease 0s infinite normal running;
        
    }
    .test{
        height: 80px;
        width: 80px;
        margin-top: 5px;
        font-size: 32px;
        font-weight: bold;
        /*position: relative;*/
        animation: myani 3.5s ease 0s infinite reverse running;   
    }
    </style>
    <span class="hello">Hello&nbsp;</span><span class="test">test</span>
    ''')