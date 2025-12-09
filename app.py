from flask import Flask, jsonify, request
from service import transform_text
from dotenv import load_dotenv
import os
import openai
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate


load_dotenv()

openai.api_key = os.getenv("LLM_API_KEY")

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


@app.route("/llm/query", methods=["POST"])
def llm_query():
    data = request.get_json()
    question = data.get("question")

    if not question:
        return jsonify({"error": "question field is required"}), 400

    try:
        llm = ChatOpenAI(
            model="gpt-3.5-turbo",
            temperature=0.7
        )
        prompt = ChatPromptTemplate.from_messages([
            ("user", "{question}")
        ])
        chain_input = prompt.format_messages(question=question)
        response = llm(chain_input)
        answer = response.content
        return jsonify({"answer": answer}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500




if __name__ == "__main__":
    print(app.url_map)
    app.run(host="0.0.0.0", port=5000, debug=True)

