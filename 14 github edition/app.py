from flask import Flask, redirect, render_template, url_for, flash, request, session, jsonify
from dotenv import load_dotenv
load_dotenv()
import os
import sqlite3
from datetime import timedelta
from werkzeug.security import check_password_hash, generate_password_hash
import random

app = Flask(__name__)
app.secret_key = os.getenv("SECRET")
app.permanent_session_lifetime = timedelta(days=7)

@app.route("/")
def index():
    return redirect("/home")

@app.route("/home")
def home():
    return "Peperoni!🍕"

@app.route("/sum")
def sumq():
    try:
        a = int(request.args.get("a"))
        b = int(request.args.get("b"))
        json_result = {
            "Title": "Calculate",
            "Content": {
                "a": a,
                "b": b,
                "result": a+b
            }
        }
        return jsonify(json_result)
    except Exception as e:
        json_result = {"error": f"{e}"}
        return jsonify(json_result)

@app.route("/api/join")
def join():
    a = request.args.get("a")
    b = request.args.get("b")
    json_result = {
        "result": f"{a} {b}"
    }
    return jsonify(json_result)

@app.route("/api/hello")
def hello():
    name = request.args.get("name")
    json_result = {
        "message": f"Hello, {name}!"
    }
    return jsonify(json_result)

@app.route("/api/repeat")
def repeat():
    text = request.args.get("text")
    count = int(request.args.get("count"))
    json_result = {
        "result": f"{text*count}"
    }
    return jsonify(json_result)

@app.route("/api/word-count")
def word_count():
    text = request.args.get("text")
    words = len(text)
    json_result = {
        "words": f"{words}"
    }
    return jsonify(json_result)

@app.route("/api/max")
def max():
    a = int(request.args.get("a"))
    b = int(request.args.get("b"))
    if a > b:
        json_result = {
            "max": f"{a}"
        }
        return jsonify(json_result)
    elif b > a:
        json_result = {
            "max": f"{b}"
        }
        return jsonify(json_result)

@app.route("/api/in_range")
def in_range():
    number = int(request.args.get("number"))
    min = int(request.args.get("min"))
    max = int(request.args.get("max"))
    if number >= min and number <= max:
        json_result = {
            "in_range": f"true"
        }
        return jsonify(json_result)
    else:
        json_result = {
            "in_range": f"false"
        }
        return jsonify(json_result)
    
@app.route("/api/random")
def random_num():
    min_num = int(request.args.get("min"))
    max_num = int(request.args.get("max"))
    if min_num > max_num or max_num < min_num:
        json_result = {
            "error": f"error"
        }
        return jsonify(json_result)
    else:
        number = random.randint(min_num, max_num)
        json_result = {
            "random": f"{number}"
        }
        return jsonify(json_result)

app.run("localhost", port=145, debug=True)