from flask import Flask, jsonify, request
from service import transform_text

app = Flask(__name__)

@app.route("/text/transform", methods=["POST"])
def transform():
    if request.method == "POST": #checking that the method is post
        data = request.get_json() #saved request as json in a variable named data
        if data:         #checking if the data is present
            text = data.get("text")  #getting the value of key and putting it in a variable
            if text:     #checking if text is present
                operation = data.get("operation")
                output = transform_text(text, operation) #tranforming our text based on the user operation
                if output:    
                    return jsonify({ "result": output }), 200
                else:
                    return jsonify({"error": "operation not defined"}), 400
            else:
                return jsonify({"error": "missing text"}), 400
        else:
            return jsonify({"error": "input required"}), 400



if __name__ == "__main__":
    app.run(debug=True)
