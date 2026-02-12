# from flask import Flask
# import sentry_sdk
# from sentry_sdk.integrations.flask import FlaskIntegration

# sentry_sdk.init(
#     dsn='https://5e0505733de04265b19a40aa8f2399d3@o4509681728684032.ingest.de.sentry.io/4509681732812880',
#     integrations=[FlaskIntegration()]
#     trace_sample_rate=1.0
#     debug=True
# )
# app=Flask(_name_)
# @app.route('/')
# def index():
#     return "Welcome tp Flask + sentry"

# @App.route("/err")
# def trigger_err():
#     division_by_zero=1/0
#     return str(division_by_zero)

# if _name=='main_':
#     app.run(debug=True)

from flask import Flask
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn='https://5e0505733de04265b19a40aa8f2399d3@o4509681728684032.ingest.de.sentry.io/4509681732812880',
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0,
    debug=True
)

app = Flask(__name__)

@app.route('/')
def index():
    return "Welcome to Flask + Sentry"

@app.route("/err")
def trigger_err():
    division_by_zero = 1 / 0
    return str(division_by_zero)

if __name__ == '__main__':
    app.run(debug=True)
