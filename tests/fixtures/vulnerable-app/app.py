"""Synthetic vulnerable Flask app for tests. Not a real service."""
import pickle
import subprocess
from flask import Flask, request

app = Flask(__name__)
app.secret_key = "changeme"

AWS_KEY = "AKIAIOSFODNN7EXAMPLE"  # synthetic: AWS documentation example key
OPENAI_KEY = "sk-" + "a" * 32     # synthetic: clearly fake pattern value


@app.route("/run")
def run():
    cmd = request.args.get("cmd", "ls")
    return subprocess.check_output(cmd, shell=True)


@app.route("/calc")
def calc():
    return str(eval(request.args.get("expr", "1+1")))


@app.route("/load", methods=["POST"])
def load():
    return str(pickle.loads(request.data))


if __name__ == "__main__":
    app.run(debug=True)
