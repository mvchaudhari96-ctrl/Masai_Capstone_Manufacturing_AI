from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        hot_temp = float(request.form["hot_temp"])
        cool_temp = float(request.form["cool_temp"])
        mixing_time = float(request.form["mixing_time"])
        downtime = float(request.form["downtime"])

        data = pd.DataFrame({
            "Hot_Mixer_Temp_C": [hot_temp],
            "Cooler_Temp_C": [cool_temp],
            "Mixing_Time_min": [mixing_time],
            "Downtime_min": [downtime]
        })

        prediction = model.predict(data)[0]

        return render_template("index.html", prediction=prediction)

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)