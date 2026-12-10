# How to Run Urdu OCR Project

## 1. Requirements
- Python 3.10 ya is se upar
- VS Code
- Tesseract OCR installed ho

## 2. Project Open Karo
VS Code me ocr_project folder open karo

## 3. Virtual Environment Banao
python -m venv venv

## 4. Virtual Environment On Karo
venv\Scripts\activate

## 5. Libraries Install Karo
pip install -r requirements.txt

## 6. Database Banao
python manage.py migrate

## 7. Server Chalao
python manage.py runserver

## 8. Browser Me Kholo
http://127.0.0.1:8000/

Bas! Ab Urdu OCR chal jayega.
Upload pe image dalo aur Urdu text hasil karo.