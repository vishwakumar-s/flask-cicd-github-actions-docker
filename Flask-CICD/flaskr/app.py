from secrets import choice

from flask import Flask, abort, render_template

app = Flask(__name__)


def first_primes(count):
    from math import isqrt

    values = []
    candidate = 2
    while len(values) < count:
        if all(candidate % d for d in range(2, isqrt(candidate) + 1)):
            values.append(candidate)
        candidate += 1
    return values


@app.get("/")
def home():
    return render_template("demo.html", title="Flask delivery demo",
                           result="Choose an endpoint to try the running service.")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/json/")
def sample():
    return {"hello": "world"}


@app.get("/hello/")
@app.get("/hello/<name>")
def greeting(name="Anonymous"):
    if name == "random":
        name = choice(("Anu", "Kavi", "Ravi", "Priya"))
    return render_template("demo.html", title="Greeting", result=f"Hello {name}.")


@app.get("/primes/")
@app.get("/primes/<int:count>")
def primes(count=0):
    if count > 1000:
        abort(400, description="Choose at most 1000 primes.")
    return render_template("demo.html", title="Prime numbers",
                           result=first_primes(count) if count else "Choose a count from 1 to 1000.")
