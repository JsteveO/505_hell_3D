from flask import Flask, render_template, request, jsonify
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import json
import os

app = Flask(__name__)

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"]

google_creds = json.loads(
    os.environ['GOOGLE_CREDENTIALS']
)

creds = ServiceAccountCredentials.from_json_keyfile_dict(
    google_creds,
    scope)


'''creds = ServiceAccountCredentials.from_json_keyfile_name(
    "credentials.json",
    scope)'''

client = gspread.authorize(creds)
sheet = client.open("data_infierno").sheet1


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['POST'])

def register():
    name = request.form.get('nombre')
    age = request.form.get('edad')
    gender = request.form.get('genero')
    whatsapp = request.form.get('whatsapp')

    # CONDICIONALES
    if age == "15-17":
        status = "DENEGADO"
        response_type = "denied"
    elif gender == "Mujer":
        status = "COVER FREE"
        response_type = "woman"
    else:
        status = "COVER 50%"
        response_type = "man"

    # FECHA
    now = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S")

    # GUARDAR EN GOOGLE SHEETS
    sheet.append_row([
        name,
        age,
        gender,
        whatsapp,
        now,
        status
    ])

    # RESPUESTA JSON
    return jsonify({
        "success": age != "15-17",
        "type": response_type,
        "name": name
    })


if __name__ == '__main__':
    app.run(debug=True)