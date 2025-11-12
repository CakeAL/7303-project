from flask import Flask, render_template, request
import json

app = Flask(__name__)

@app.route('/show', methods=['POST'])
def show_result():
    # 接收 JSON 数据
    data = request.get_json()
    if not data:
        return "没有收到结果数据", 400
    return render_template('result.html', results=data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)