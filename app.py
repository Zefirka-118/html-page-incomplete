from flask import Flask, render_template

app = Flask(__name__)



#request -> petición
#response -> respuesta
#client -> cliente

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/welcome')
def index():
    return render_template('welcome.html')



if __name__ == '__main__':
    app.run()