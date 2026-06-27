from flask import Flask
from flask import render_template as rt

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Welcome to my Flask App!</h1><p>This is my home page.</p><a href='/about'>About page</a><br><a href='/info'>info</a>"

@app.route('/about')
def about():
    return"<h1>About Us</h1><p>Learn more about our company.</p>"

@app.route('/info')
def info():
    return rt('task1copy.html')  

if __name__=='__main__':
    app.run(debug=True)