from flask import Flask, render_template
import json
import os

app = Flask(__name__)

# Load menu data
def load_menu():
    filepath = os.path.join(os.path.dirname(__name__), 'menu_data.json')
    with open(filepath, 'r') as f:
        return json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    menu_data = load_menu()
    return render_template('menu.html', menu=menu_data)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
