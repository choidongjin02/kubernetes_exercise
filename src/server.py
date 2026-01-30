from flask import Flask
import sys

app = Flask(__name__)

@app.route('/')
def health_check():
    return "Server is Healthy and Running!"

# 이 줄이 핵심입니다. 어떤 인자가 들어오든 무시하고 5000번 포트로 고정합니다.
if __name__ == "__main__":
    print("Flask Server Starting...", file=sys.stderr)
    app.run(host='0.0.0.0', port=5000, debug=False)
