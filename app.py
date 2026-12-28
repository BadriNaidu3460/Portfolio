from flask import Flask, abort, redirect, render_template

from data import EDUCATION, LANGUAGES, LINKS, PROFILE, PROJECTS, SKILLS

app = Flask(__name__)


@app.route("/")
def home():
    return render_template(
        "index.html",
        profile=PROFILE,
        education=EDUCATION,
        skills=SKILLS,
        languages=LANGUAGES,
        projects=PROJECTS,
    )


@app.route("/linkedin")
def linkedin():
    return redirect(LINKS["linkedin"], code=302)


@app.route("/github")
def github():
    return redirect(LINKS["github"], code=302)


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html", profile=PROFILE), 404


if __name__ == "__main__":
    app.run(debug=True)
