from flask import Flask, render_template, request
import statistics

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = {}
    if request.method == 'POST':
        data = request.form.get('data')
        numbers = list(map(float, data.split(',')))
        
        result['mean'] = statistics.mean(numbers)
        result['median'] = statistics.median(numbers)
        result['mode'] = statistics.mode(numbers)

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)