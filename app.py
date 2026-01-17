from flask import Flask, request, jsonify

app = Flask(__name__)

notes = []

@app.route("/")
def home():
    return {"status": "Notes API is running"}

@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()

    if not data or "text" not in data:
        return {"error": "Note text is required"}, 400

    note = {
        "id": len(notes) + 1,
        "text": data["text"]
    }

    notes.append(note)
    return note, 201

@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
