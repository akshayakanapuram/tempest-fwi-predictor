from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and scaler
model = pickle.load(open('ridge.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open('ridge.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = [
        float(request.form['Temperature']),
        float(request.form['RH']),
        float(request.form['Ws']),
        float(request.form['Rain']),
        float(request.form['FFMC']),
        float(request.form['DMC']),
        float(request.form['ISI'])
    ]

    data = np.array([data])
    data = scaler.transform(data)

    result = model.predict(data)
    fwi = result[0]

    # Risk classification
    if fwi < 5:
        risk = "Low 🔵"
    elif fwi < 15:
        risk = "Moderate 🟡"
    else:
        risk = "High 🔴"

    return render_template('home.html', prediction=fwi, risk=risk)


if __name__ == "__main__":
    app.run(debug=True)
