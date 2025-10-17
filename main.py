from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')



@app.route('/welcome', methods=['GET', 'POST'])
def welcome():
    name = None

    email = None

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

    return render_template('welcome.html', name=name, email=email)

@app.route("/find", methods=["GET", "POST"])
def find_dermatologist():
    results = None
    if request.method == "POST":
        location = request.form.get("location")

        results = [{"name": "Test Dermatology Clinic", "address": f"Near {location}"}]
    return render_template("find.html", results=results)

@app.route('/oily')
def oily():
    return render_template('oily.html')

@app.route('/dry')
def dry():
    return render_template('dry.html')

@app.route('/sensitive')
def sensitive():
    return render_template('sensitive.html')

@app.route('/combination')
def combination():
    return render_template('combination.html')

@app.route('/skinsurvey')
def skinsurvey():
    return render_template('skinsurvey.html')

@app.route('/ed')
def ed():
    return render_template('ed.html')

@app.route('/submit')
def submit():
    return render_template('submit.html')

@app.route('/result', methods=['POST'])
def result():
    answers = [
        request.form.get('q1'),
        request.form.get('q2'),
        request.form.get('q3'),
        request.form.get('q4')
    ]

    counts = {
        'A': 0,
        'B': 0,
        'C': 0,
        'D': 0
    }

    for answer in answers:
        if answer in counts:
            counts[answer] += 1

    skin_type = max(counts, key=lambda x: counts[x])

    redirect_map = {
        'A': 'dry.html',
        'B': 'sensitive.html',
        'C': 'combination.html',
        'D': 'oily.html'
    }

    result_page = redirect_map.get(skin_type, 'sensitive.html')

    return redirect(url_for('static', filename=result_page))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)