from flask import Flask, render_template
from datahandler import db_handler

app = Flask(__name__)
db = db_handler.DB_layer("./database/test.db")
print(db)

def read_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content

@app.route("/")
def index():
    return render_template("./index.html")

@app.route("/static/<file_type>/<file_name>")
def serve_static(file_type = None, file_name = None):
    if not file_type or not file_name:
        abort(401)
    return read_file(f'./static/{file_type}/{file_name}')

@app.errorhandler(404)
def error404(error):
    return render_template("error404.html")
