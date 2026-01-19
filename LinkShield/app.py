from flask import Flask, render_template, request 
import re, os, json
from modules.phishing_detector import phishing_detect_
from modules.url_scanner import check_url_
from modules.password_checker import check_password_


app = Flask(__name__)


# home 
@app.route('/')
def home():
    return render_template("index.html")



# url-scanner
@app.route('/url-scanner', methods = ['GET','POST'])
def url_scanner():
    result = None
    url = ''
    if request.method == 'POST':
        url = request.form.get('url')
        
        result = check_url_(url)
    
    return render_template('url_scanner.html', result = result, data = url,title = "URL Scanner")




# password-checker
@app.route('/password-checker', methods = ['GET', 'POST'])
def password_checker():
    strength =  None
    pwd = ''
    if request.method == 'POST':
        
        pwd = request.form.get('password')
        
        strength = check_password_(pwd)
        print(pwd)
    
    return render_template('password_checker.html', result = strength, data = pwd, title = 'Password Checker')




# phishing-detector
@app.route('/phishing-detector', methods = ['GET', 'POST'])
def email_breach():
    result = None
    content = ''
    if request.method == 'POST':
        content = request.form.get('email_content', "")
        result = phishing_detect_(content)

    return render_template('phishing_detector.html', result = result,data = content, title = 'Email Checker')



# awareness
@app.route('/awareness')
def awareness():
    # load json
    video_path = os.path.join(app.root_path, 'db','aware_video_dataset.json')
    pdf_path = os.path.join(app.root_path, 'db','aware_pdf_dataset.json')
    
    with open(video_path, 'r', encoding='utf-8') as f:
        videos = json.load(f)
    
    with open(pdf_path, 'r', encoding='utf-8') as f:
        pdfs = json.load(f)
    
    
    return render_template('awareness.html', title = 'Awareness Programs', videos = videos, pdfs = pdfs)



if __name__ == '__main__':
    app.run(debug=True)