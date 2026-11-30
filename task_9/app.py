import subprocess
from bottle import route,request,response,run

@route("/", method="POST")
def hello():
    if request.headers.get("Test") == "Hello":
        return("Hello, World!")
    response.status = 403
    return("Access denied")

@route("/health")
def health():
    cmd = ["ping", "-c", "3", "77.88.8.8"]
    if subprocess.run(cmd).returncode == 0:
        response.status = 200
        return("OK")
    else:
        return("Error")

run(host = "0.0.0.0", port = 8080)
