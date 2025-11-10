# Project 7303 Microservice Workload with Container Isolation

## 3.1 Cloud Computing and Container Setup
1. 在虚拟机中安装 Docker
![](./pics/1.png)
2. 编写一个服务：  
* 见`grade_service`文件夹  
* 构建并运行
```bash
docker build -t grade-web .
docker run -p 5000:5000 grade-web
```
* 效果：
![](./pics/2.png)
![](./pics/3.png)
![](./pics/4.png)
3. 