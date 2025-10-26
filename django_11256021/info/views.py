from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def whoami(request):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>個人資訊</title>
        <style>
            body {
                font-family: Arial, "Microsoft JhengHei", sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                background-color: #f0f0f0;
            }
            .container {
                text-align: center;
                background-color: white;
                padding: 50px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            }
            h1 {
                color: #333;
                font-size: 32px;
                margin: 10px 0;
            }
            p {
                color: #666;
                font-size: 24px;
                margin: 10px 0;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>台北商業大學</h1>
            <p>五專資管科</p>
            <p>11256021</p>
            <p>詹沂芸</p>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)


def home(request):
    """Render a simple homepage that links to the whoami page."""
    return render(request, 'info/home.html')
