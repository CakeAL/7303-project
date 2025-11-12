# Project 7303 Microservice Workload with Container Isolation

## 3.1 Cloud Computing and Container Setup
1. 在虚拟机中安装 Docker
![](./pics/1.png)
2. 编写一个服务：  
* 见`grade_service`文件夹(commit: `ce22405`)  
* 构建并运行
```bash
# cd grade_service
docker build -t grade-web .
docker run -p 5000:5000 grade-web
```
* 服务grade_service的描述
1. 显示上传表单
    * 路由：GET /
    * 返回一个 HTML 表单，允许用户上传 CSV 文件。
2. 处理上传文件并计算成绩
    * 路由：POST /upload
    * 接收用户上传的 CSV 文件。
    * 保存文件到本地（uploaded.csv）。
    * 读取 CSV 内容，跳过表头。
    * 对每个学生：
        * 计算 总分（所有科目分数之和）。
        * 计算 最大分差（最高分 - 最低分）。
    * 将结果传递给模板 result.html，渲染为 HTML 表格。
* 效果：
![](./pics/2.png)
![](./pics/3.png)
![](./pics/4.png)
## 3.2 Development of Microservice
将服务分解为多个微服务。  
* 见grade_microservice文件夹(commit: `dc18f1f`)
* 构建并运行
```bash
# cd grade_microservice
docker-compose up --build
```
* 微服务frontend的描述：
1. 显示上传表单
    * **路由**：`GET /`
    * **功能**：返回一个 HTML 表单，允许用户上传 CSV 文件。
2. 处理上传文件并转发到微服务
    * **路由**：`POST /upload`
    * **功能**：
        * 接收用户上传的 CSV 文件。
        * 验证文件是否存在且扩展名为 `.csv`。
        * 保存文件到本地目录 `/tmp`。
        * 将文件通过 `POST` 请求发送到 **processing 微服务**（`http://processing:5000/process`）。
        * 如果处理成功，将返回的 JSON 数据通过 `POST` 请求发送到 **result 微服务**（`http://result:5000/show`）。
        * 返回 result 微服务的响应内容和状态码。
* 微服务processing的描述：
1. 接收并处理上传的 CSV 文件
    * **路由**：`POST /process`
    * **功能**：
        * 检查请求中是否包含文件。
        * 验证文件名是否为空。
        * 保存文件到本地目录 `/tmp`。
        * 读取 CSV 文件内容，跳过表头。
        * 对每一行（每个学生）：
            * 获取学生姓名。
            * 将后续列转换为整数分数。
            * 计算 **总分**（所有科目分数之和）。
            * 计算 **最大分差**（最高分 - 最低分）。
        * 将结果以 JSON 格式返回，结构为列表，每个元素包含 `(姓名, 总分, 最大分差)`。
* 微服务result的描述：
1. 显示处理结果
    * **路由**：`POST /show`
    * **功能**：
        * 接收来自 processing 微服务的 JSON 数据。
        * 验证数据是否存在。
        * 将结果传递给模板 `result.html`，渲染为 HTML 表格。

* 效果：
![](./pics/5.png)
网页显示同上