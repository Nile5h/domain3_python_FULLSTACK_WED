from flask import Flask , render_template
from datetime import datetime
app = Flask(__name__)

@app.route('/about')
def about():
    return"<h1>About Us</h1><p>Learn more about our company.</p>"

@app.route('/info')
def info():
    return rt('task1copy.html')  

@app.route('/')
def home():
    return render_template('index.html',
    username="John",
    date = datetime.now().strftime("%Y-%m-%d"),
    items=['Apple','Banana','Orange'])


if __name__=='__main__':
    app.run(debug=True)