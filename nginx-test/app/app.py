from flask import Flask
from flask import request

app = Flask(__name__)


@app.route("/")
def index():

    return {
        "xff": request.headers.get(
            "X-Forwarded-For"
        )
    }


app.run(
    host="0.0.0.0",
    port=5000
)