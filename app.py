from flask import Flask, render_template, request
from checker import check_url_safety
import datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        if url:
            result = check_url_safety(url)
            result['timestamp'] = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)