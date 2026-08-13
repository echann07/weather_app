from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    city = request.args.get("city", "")
    return render_template("index.html", city=city)
    

if __name__ == "__main__":
    app.run(debug = True)