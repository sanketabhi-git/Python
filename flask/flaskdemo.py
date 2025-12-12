from flask import Flask, request

app = Flask(__name__)
@app.route('/',methods=["GET"]) #GET method is to get data like which employee
def index():
    return '<h1>Hello World!</h1>'

# @app.route('/<string:name>',methods=['GET']) #post creates new  entry on server
# def hello(name):
#     return '<h1>Hello %s!</h1>' % name

@app.route('/hellos',methods=['GET'])
def hellos():
    return request.args.get("xyz")

@app.route('/add',methods=['POST'])
def add():
    return request.get_json()