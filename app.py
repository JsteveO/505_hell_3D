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
            "name": name
        })

    return jsonify({
        "success": True,
        "name": name
    })

    
'''
@app.route('/welcome')
def welcome():
    return render_template('welcome.html')'''


if __name__ == '__main__':
    app.run(debug=True)