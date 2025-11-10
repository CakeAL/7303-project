from flask import Flask, request, render_template
import csv
import os

app = Flask(__name__)


@app.route("/")
def upload_form():
    return """
    <h2>上传成绩表 CSV 文件</h2>
        <form action="/upload" enctype="multipart/form-data" method="POST">
        <input type="file" name="file">
        <input type="submit" value="上传并处理">
    </form>
    """


@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["file"]
    if not file or not file.filename.endswith(".csv"):
        return "请上传一个 CSV 文件。"

    filepath = os.path.join("uploaded.csv")
    file.save(filepath)

    results = []
    with open(filepath, newline="", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        headers = next(reader)  # 跳过表头
        for row in reader:
            name = row[0]
            scores = list(map(int, row[1:])) # 读取分数
            total = sum(scores) # 计算总分
            max_diff = max(scores) - min(scores) # 计算最大分差
            results.append((name, total, max_diff))

    return render_template("result.html", results=results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
