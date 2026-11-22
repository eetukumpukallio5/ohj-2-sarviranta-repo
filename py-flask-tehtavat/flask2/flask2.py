#Toteuta Flask-taustapalvelu, joka saa URL-osoitteessa englanninkielisen sanan ja palauttaa sen suomenkielisen käännöksen JSON-muodossa. 
#Tallenna englanti–suomi-sanakirja levylle erilliseen JSON-tiedostoon. (10p)  
#Esimerkiksi sanan ”hello” GET-pyynnön http://127.0.0.1:3000/translate/hello on palautettava: 
#json { "English": "hello", "Finnish": "hei" }

import json
from flask import Flask, Response
app = Flask(__name__)
@app.route("/translate/<word>")
def translate(word):
    try:
        with open("py-flask-tehtavat/flask2/dictionary.json", "r") as file:
            data = json.load(file)
        
        response = {
            "English": word,
            "Finnish": data[word]
        }
        return response

    except:
        response = {
            "message": "Word not found",
            "status": 404
        }
        json_response = json.dumps(response)
        http_response = Response(response=json_response, status=404, mimetype="application/json")
        return http_response

@app.route("/words")
def word_list():
    response = {}
    with open("py-flask-tehtavat/flask2/dictionary.json", "r") as file:
        data = json.load(file)
    keys = list(data.keys())
    return keys

@app.errorhandler(404)
def page_not_found(error_code):
    response = {
        "message": "Invalid endpoint",
        "status": 404
    }
    json_response = json.dumps(response)
    http_response = Response(response=json_response, status=404, mimetype="application/json")
    return http_response

if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)