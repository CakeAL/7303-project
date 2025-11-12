from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)
UPLOAD_FOLDER = "/tmp"
PROCESSING_URL = "http://processing:5000/process"
RESULT_URL = "http://result:5000/show"

@app.route("/")
def upload_form():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]
    if not file or not file.filename.endswith(".csv"):
        return "请上传一个 CSV 文件。"

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    # 转发文件到 processing 微服务
    with open(filepath, "rb") as f:
        response = requests.post(PROCESSING_URL, files={"file": f})

    # 转发处理结果到 result 微服务
    if response.status_code == 200:
        response = requests.post(RESULT_URL, json=response.json())
    return response.text, response.status_code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
