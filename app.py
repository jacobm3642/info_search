import os
from flask import Flask, render_template, flash, request, redirect, url_for, send_from_directory
from datahandler import db_handler, embeding
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = './uploads/'
ALLOWED_EXTENSIONS = {'txt'}

app = Flask(__name__, static_folder='static', static_url_path='/static')
db = db_handler.DB_layer("./database/test.db")

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def read_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        content = file.read()
    return content

@app.route("/")
def index():
    return render_template("./index.html")

@app.route("/search/")
def search():
    query = str(request.args.get("query"))
    count = int(request.args.get("count"))
    return render_template("documentViewer.html", text = db.knn_search(query, count)[0][1])

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            try:
                db.embed_document(filename)
            except:
                return "invaild file"
            return redirect("/")
    return render_template("upload.html")

@app.errorhandler(404)
def error404(error):
    return render_template("error404.html")


@app.route('/uploads/<name>')
def download_file(name):
    return send_from_directory(app.config["UPLOAD_FOLDER"], name)
