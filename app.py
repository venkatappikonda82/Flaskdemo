from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "change-this-in-production"

@app.context_processor
def inject_current_year():
    from datetime import datetime
    return {"current_year": datetime.utcnow().year}

@app.route("/")
def home():
    return render_template("index.html", active="home")

@app.route("/about")
def about():
    return render_template("about.html", active="about")

@app.route("/services")
def services():
    return render_template("services.html", active="services")

@app.route("/team")
def team():
    return render_template("team.html", active="team")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please complete all fields before sending the message.", "danger")
            return redirect(url_for("contact"))

        flash("Thank you for your message! We will get back to you soon.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html", active="contact")

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html", active=""), 404

if __name__ == "__main__":
    app.run(debug=True)
