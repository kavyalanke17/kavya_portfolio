from flask import Flask, render_template, request

app = Flask(__name__, template_folder='.', static_folder='.',static_url_path='')

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check-number", methods=["POST"])
def check_number():

    number = int(request.form["number"])

    if number % 2 == 0:
        result = f"{number} is an Even Number"
    else:
        result = f"{number} is an Odd Number"

    return render_template(
        "index.html",
        result=result
    )


@app.route("/contact", methods=["POST"])
def contact():

    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    return render_template(
        "index.html",
        contact_result=f"Thank you {name}! Your message was received."
    )


if __name__ == "__main__":
    app.run(debug=True)
