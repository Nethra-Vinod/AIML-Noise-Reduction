from flask import Flask, request, jsonify, send_file
import os

app = Flask(__name__)

SESSIONS_DIR = "sessions"
os.makedirs(SESSIONS_DIR, exist_ok=True)

current_session = None

@app.route("/start_session", methods=["POST"])
def start_session():
    global current_session
    session_id = f"session_{len(os.listdir(SESSIONS_DIR)) + 1}"
    path = os.path.join(SESSIONS_DIR, session_id)
    os.makedirs(path, exist_ok=True)

    current_session = session_id
    return jsonify({"session_id": session_id})


@app.route("/upload_audio", methods=["POST"])
def upload_audio():
    global current_session
    if not current_session:
        return "No active session", 400

    audio_data = request.data
    file_path = os.path.join(SESSIONS_DIR, current_session, "raw.wav")

    with open(file_path, "ab") as f:
        f.write(audio_data)

    return "Audio chunk received", 200


@app.route("/list_sessions", methods=["GET"])
def list_sessions():
    return jsonify(os.listdir(SESSIONS_DIR))


@app.route("/audio/<session>/<audio_type>", methods=["GET"])
def get_audio(session, audio_type):
    file_path = os.path.join(SESSIONS_DIR, session, f"{audio_type}.wav")
    return send_file(file_path, as_attachment=False)


if __name__ == "__main__":
    app.run(debug=True)
