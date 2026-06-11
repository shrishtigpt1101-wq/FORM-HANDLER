from flask import Flask, request, render_template
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.urandom(24)

@app.route("/", methods=["GET", "POST"])
def contact():
    submitted = False
    name = ""
    email = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()

        if name and email:
            with open("file.txt", "w") as f:
                f.write(f"The name is {name} and email is {email}\n")
            submitted = True

    return render_template("contact.html", submitted=submitted, name=name, email=email)

if __name__ == "__main__":
    app.run(debug=True)
