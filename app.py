from flask import Flask,request,session

app = Flask(__name__)

patients = [
    {"id" : 1, "name" : "Ali Hassan", "condition" : "Flu"},
    {"id" : 2, "name" : "Sara Khan", "condition" : "Diabetes"}
]

next_id = 3

@app.route('/api/patients', method=["GET"])
def get_all():

    return jsonify(patients)


@app.route('/api/patients/<int:p_id>' , method=["GET"])
def get_one(p_id):
    for p in patients :
        if p["id"] == p_id :
            pat = patients[p]
    
    return jsonify(pat)

@app.route('/api/patients', method=["POST"])
def post_one():
    data = request.json()
    if not data or not data["name"] or not data["condition"] :
        return jsonify({"error" : "No data posted"})
    for n in patients[next_id] :
        n["name"] = data["name"]
        n["condition"] = data["condition"]
    next_id = next_id + 1
    return jsonify(patients[next_id - 1])

@app.route('/api/patients/<int:p_id>', method=["PUT"])
def put_one(p_id):
    data = request.json()
    if not data or not data["name"] or not data["condition"] :
        return jsonify({"error" : "No data posted"})
    for p in patients :
        if p["id"] == p_id :
            p["name"] = data["name"]
            p["condition"] = data["condition"]

            return jsonify(p)
    


@app.route('/api/health')
def health():
    return jsonify({"status" : "OK", "state" : "App is running"})






if __name__ == "__main__":
    Flask(debug=True, host='0.0.0.0', port=5000)