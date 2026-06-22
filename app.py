
from flask import Flask, render_template, request
from modules.hash_demo import create_hash
from modules.strength import password_strength
from modules.entropy import calculate_entropy

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
    result={}
    if request.method=="POST":
        password=request.form["password"]
        result={
            "hash":create_hash(password),
            "strength":password_strength(password),
            "entropy":calculate_entropy(password)
        }

    return render_template("index.html",result=result)

if __name__=="__main__":
    app.run(debug=True)
