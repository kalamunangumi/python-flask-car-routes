from flask import Flask

existing_models = ['Beedle', 'Crossroads', 'M2', 'Panique']

app = Flask(__name__)

@app.route('/')
def hello():
    return "Welcome to Flatiron Cars"

@app.route('/<model>')
def car(model):
    if model in existing_models:
        return {
            'car': model
        }
    else:
        return {
            'error': 'Car model not found'
        }, 404

if __name__ == '__main__':    
    app.run(port=5555, debug=True)
