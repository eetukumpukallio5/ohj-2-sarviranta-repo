#Toteuta Flask-taustapalvelu (backend), joka kertoo, onko URL-osoitteessa annettu luku alkuluku vai ei. 
#Käytä pohjana aiempaa alkulukutehtävää. 
#Esimerkiksi luvun 31 GET-pyyntö (request) lähetetään osoitteeseen http://127.0.0.1:3000/prime_number/31. 
#Vastauksen (response) on oltava muotoa {"Number": 31, "isPrime": true}. (4p)

import json
from flask import Flask, Response
app = Flask(__name__)
@app.route("/prime_number/<number>")
def calculate_prime(number):
    try:
        number = int(number)
        is_prime = True

        for luku in range(2, number):
            if number % luku == 0:
                is_prime = False

        if number < 2:
            is_prime = False

        response = {
            "Number": number,
            "isPrime": is_prime
        }
        return response

    except ValueError:
        response = {
            "message": "Invalid number as addend",
            "status": 400
        }
        json_response = json.dumps(response)
        http_response = Response(response=json_response, status=400, mimetype="application/json")
        return http_response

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