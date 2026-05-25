from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():

    name = request.form.get('nombre')
    age = request.form.get('edad')
    gender = request.form.get('genero')
    whatsapp = request.form.get('whatsapp')



    print(name, age, gender, whatsapp)

        # VALIDAR EDAD

    if age == "15-17":
        return jsonify({
            "success": False,
            "type": "denied",
            "name": name,
            "message": "Registro denegado"

        })

    if gender == "Mujer":
        return jsonify({
            "success": True,
            "type": "woman",
            "name": name,
            "message": "Cover Free"
        })

    return jsonify({
        "success": True,
        "type": "man",
        "name": name,
        "message": "Cover 50%"
    })

    
'''
@app.route('/welcome')
def welcome():
    return render_template('welcome.html')'''


if __name__ == '__main__':
    app.run(debug=True)