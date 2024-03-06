import utils.session
import pickle

import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)
model = pickle.load(open("model.pkl", "rb"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/hello")
def hello():
    return "hello"


@app.route("/predict", methods=["GET", "POST"])
def predict():
    val1 = request.form["bedrooms"]
    val2 = request.form["bathrooms"]
    val3 = request.form["floors"]
    val4 = request.form["yr_built"]
    arr = np.array([val1, val2, val3, val4])
    arr = arr.astype(np.float64)
    pred = model.predict([arr])

    return render_template("index.html", data=int(pred))


if __name__ == "__main__":
    app.run()
