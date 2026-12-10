from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from PIL import Image, ImageEnhance
import easyocr
import numpy as np

reader = easyocr.Reader(['ur', 'en'], gpu=False)

def home(request):
    text = ""
    image_url = None
    if request.method == 'POST' and request.FILES.get('image'):
        img_file = request.FILES['image']

        # 1. Image ko save karo taake baad me bhi nazar aaye
        fs = FileSystemStorage()
        filename = fs.save(img_file.name, img_file)
        image_url = fs.url(filename)

        # 2. Ab saved image se OCR karo
        img = Image.open(fs.path(filename)).convert('RGB')
        result = reader.readtext(np.array(img), detail=0, paragraph=True)
        text = " ".join(result)

    return render(request, 'home.html', {'text': text, 'image_url': image_url})