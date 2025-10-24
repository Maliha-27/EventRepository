from flask import Flask, render_template, request

app = Flask(__name__)
users = []

@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        users.append({'name': name, 'email': email})
        return f"Thank you {name}, you are registered!"
    return render_template('register.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
