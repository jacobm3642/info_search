from flask import Flask, render_template
from datahandler import db_handler, embeding

app = Flask(__name__, static_folder='static', static_url_path='/static')
db = db_handler.DB_layer("./database/test.db")
print(db)

def read_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content

@app.route("/")
def index():
    return render_template("./index.html")

@app.route("/search/<query>")
def search(query):
    return render_template("documentViewer.html", text = db.knn_search(query, 1)[0][1])

@app.errorhandler(404)
def error404(error):
    return render_template("error404.html")
