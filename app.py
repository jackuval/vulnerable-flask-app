from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/lookup', methods=['GET'])
def lookup():
    """
    This endpoint is intentionally vulnerable to command injection.
    It takes a 'hostname' parameter and uses it in a system command.
    Example of a vulnerable call: /lookup?hostname=8.8.8.8
    Example of an exploit: /lookup?hostname=8.8.8.8; ls -la
    """
    hostname = request.args.get('hostname')
    if not hostname:
        return "Please provide a 'hostname' parameter.", 400

    # VULNERABILITY: User input is directly concatenated into a system command.
    result = os.popen("ping -c 1 " + hostname).read()
    return f"<pre>Pinging {hostname}...\\n\\n{result}</pre>", 200

if __name__ == '__main__':
    # Running in debug mode is also a security risk in production.
    app.run(host='0.0.0.0', port=5000, debug=True)
