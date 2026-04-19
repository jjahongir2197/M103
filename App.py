from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/age", methods=["GET", "POST"])
def age():
    if request.method == "POST":
        age = int(request.form["age"])

        if age < 7:
            msg = "Bola"
        elif age < 18:
            msg = "O‘smir"
        else:
            msg = "Katta"

        return render_template("result10.html", msg=msg)

    return render_template("index10.html")

if __name__ == "__main__":
    app.run(debug=True)
