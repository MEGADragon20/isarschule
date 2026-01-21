from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate")
def calculate_grade():
    sa = request.args.get("sa", type=int)
    noten = [int(i) for i in request.args.get("noten", type=str).split(",")]
    hefte = [int(i) for i in request.args.get("heft", type=str).split(",")]

    halb_schnitt = (2*sum(noten)+sum(hefte)) / (2*len(noten)+len(hefte))
    schnitt = round((sa + halb_schnitt)/2,2)

    return render_template("result.html", schnitt=schnitt)


if __name__ == "__main__":
    app.run(debug=True)