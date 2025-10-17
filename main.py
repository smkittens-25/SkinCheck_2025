from flask import Flask
from flask.templating import render_template, request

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


if __name__ == '__main__':
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Route to display the quiz page
@app.route('/')
def quiz():
    # Assuming your HTML file is named 'quiz.html' and is in a 'templates' folder
    return render_template('quiz.html')

# Route to process the form submission (from action="/result" method="POST")
@app.route('/result', methods=['POST'])
def result():
    # 1. Get the answers from the submitted form
    # request.form is a dictionary-like object containing all form data
    answers = [
        request.form.get('q1'),
        request.form.get('q2'),
        request.form.get('q3'),
        request.form.get('q4')
    ]

    # 2. Count the frequency of each answer (A, B, C, D)
    counts = {
        'A': 0, # Dry
        'B': 0, # Normal
        'C': 0, # Combination
        'D': 0  # Oily
    }

    for answer in answers:
        if answer in counts:
            counts[answer] += 1

    # 3. Determine the skin type (the letter with the highest count)
    # Using the max() function to find the key (A, B, C, or D) with the highest value
    # key=counts.get is the function that determines the sort order (by the count value)
    skin_type = max(counts, key=counts.get)

    # 4. Map the result to the corresponding HTML file
    redirect_map = {
        'A': 'dry.html',
        'B': 'normal.html',
        'C': 'combination.html',
        'D': 'oily.html'
    }

    # 5. Get the filename for redirection
    result_page = redirect_map.get(skin_type, 'normal.html') # Default to normal.html if something goes wrong

    # 6. Redirect the user to the correct HTML file
    # redirect(url_for('static', filename=result_page)) will redirect to a file in your 'static' folder
    # If the result pages are templates, you would use return render_template(result_page)
    # Since your prompt implies separate files, we assume they are static or in a dedicated templates folder.

    # **Assuming dry.html, normal.html, etc., are in your 'templates' folder:**
    # return render_template(result_page)

    # **If you want a true URL redirect to external files, you can use:**
    return redirect(url_for('static', filename=result_page))


if __name__ == '__main__':
    # Make sure to set up your Flask environment (run 'pip install flask')
    app.run(debug=True)