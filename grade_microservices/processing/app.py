from flask import Flask, request, jsonify
import csv
import os

app = Flask(__name__)
UPLOAD_FOLDER = '/tmp'

@app.route('/process', methods=['POST'])
def process_file():
    if 'file' not in request.files:
        return jsonify({'error': '没有文件上传'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '文件名为空'}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    results = []
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        headers = next(reader)  # 跳过表头
        for row in reader:
            name = row[0]
            scores = list(map(int, row[1:]))
            total = sum(scores)
            max_diff = max(scores) - min(scores)
            results.append((name, total, max_diff))


    return jsonify(results)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
