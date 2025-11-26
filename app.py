from flask import Flask, render_template, request
import pickle
import re

app = Flask(__name__)

vector = pickle.load(open("vectorize.pkl", 'rb'))
model = pickle.load(open("phishing.pkl", 'rb'))

@app.route("/", methods=['GET', 'POST'])
def index():
    message = None
    color = None

    if request.method == "POST":
        url = request.form.get("url")

        if not url or url.strip() == "":
            message = "Please enter a website URL"
            color = "text-red-500"
            return render_template("index.html", message=message, color=color)

        cleaned_url = re.sub(r'^https?://(www\.)?', '', url)

        pred = model.predict(vector.transform([cleaned_url]))[0]

        if pred == 'bad':
            message = "⚠ This is a phishing website!"
            color = "text-red-500"
        elif pred == 'good':
            message = "✔ This website is safe to open"
            color = "text-green-600"
        else:
            message = "Something went wrong"
            color = "text-red-500"

        return render_template("index.html", message=message, color=color)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)


