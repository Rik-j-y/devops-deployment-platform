# Linux + Docker 自动化部署与运维平台

## 1. 项目介绍

本项目基于 Linux 和 Docker，搭建了一套多容器 Web 应用部署环境。

通过 Docker Compose 对 Flask、MySQL 和 Nginx 进行统一编排，实现应用服务、数据库服务和反向代理服务的协同运行。

同时编写 Shell 自动化部署脚本，实现 Docker Compose 配置检查、镜像构建、服务启动、容器状态检查以及 HTTP 接口验证，减少手动部署操作。

## 2. 项目架构

项目采用 Nginx + Flask + MySQL 三层架构。

```text
客户端
  |
  v
Nginx（反向代理，80端口）
  |
  v
Flask（应用服务，5000端口）
  |
  v
MySQL（数据库服务，3306端口）

```

各组件职责：

- **Nginx**：接收客户端 HTTP 请求，并将请求反向代理到 Flask。
- **Flask**：处理业务逻辑，提供用户数据 API。
- **MySQL**：存储和管理用户数据。
- **Docker Compose**：统一编排和管理多个容器。
- **Shell**：自动执行项目部署、服务状态检查和 HTTP 接口验证。

## 3. 技术栈

| 技术 | 用途 |
|---|---|
| Linux（CentOS Stream 10） | 项目运行环境 |
| Docker | 应用容器化 |
| Docker Compose | 多容器编排 |
| Python 3.12 | 应用开发语言 |
| Flask | Web 应用框架 |
| MySQL 8.4 | 数据存储 |
| Nginx | HTTP 反向代理 |
| Shell | 自动化部署脚本 |
| Git | 项目版本管理 |

## 4. 项目目录结构

```text
devops-project/
├── app/
│   ├── app.py              # Flask 应用及 API 接口
│   ├── db.py               # MySQL 数据库连接
│   ├── Dockerfile          # Flask 镜像构建文件
│   ├── requirements.txt    # Python 项目依赖
│   ├── index.html          # 首页文件
│   ├── templates/
│   │   └── form.html       # 表单页面模板
│   └── test_db.py          # 数据库连接测试
├── nginx/
│   └── default.conf        # Nginx 反向代理配置
├── scripts/
│   └── deploy.sh           # 自动化部署脚本
├── backup/                 # 数据备份目录
├── data/                   # 项目数据目录
├── logs/                   # 日志目录
├── compose.yaml            # Docker Compose 编排配置
└── README.md               # 项目说明文档
```

## 5. 环境要求

运行本项目需要准备以下环境：

- Linux：CentOS Stream 10
- Docker：支持容器运行
- Docker Compose：支持多容器编排
- Git：用于项目版本管理
- 网络：能够正常拉取 Docker 镜像和 Python 依赖

项目使用的主要组件版本：

- Python：3.12
- Flask：3.1.3
- MySQL：8.4
- Nginx：官方 Docker 镜像


## 6. 部署步骤

### 6.1 克隆项目

```bash
git clone https://github.com/Rik-j-y/devops-deployment-platform.git
cd devops-deployment-platform
```

### 6.2 配置环境变量

在项目根目录创建 `.env` 文件：

```bash
vim .env
```

填写数据库密码：

```env
MYSQL_ROOT_PASSWORD=your_password
```

将 `your_password` 替换为自己的数据库密码。不要将真实密码上传到 GitHub。

### 6.3 准备 Docker 网络和数据卷

项目使用外部 Docker 网络 `my-network` 和数据卷 `mysql-data`。

首次部署时，如果它们不存在，需要创建：

```bash
docker network create my-network
docker volume create mysql-data
```

如果已经存在，则不需要重复创建。

### 6.4 启动项目

```bash
chmod +x scripts/deploy.sh
./scripts/deploy.sh
```

部署脚本会执行以下操作：

- 检查 Docker Compose 配置
- 构建 Flask 镜像
- 启动项目服务
- 检查容器运行状态
- 重试检查 HTTP 接口，确认服务是否正常响应

## 7. API 接口说明

项目通过 Flask 提供 Web 页面和 REST API 接口。

### 7.1 用户数据接口

| 请求方法 | 接口路径 | 功能 |
|---|---|---|
| GET | `/users` | 查询所有用户 |
| POST | `/users` | 新增用户 |
| PUT | `/users/<user_id>` | 修改指定用户 |
| DELETE | `/users/<user_id>` | 删除指定用户 |

### 7.2 其他接口

| 请求方法 | 接口路径 | 功能 |
|---|---|---|
| GET | `/` | 首页 |
| GET | `/user/<username>` | 根据用户名返回信息 |
| GET | `/user` | 获取用户查询参数 |
| GET | `/form` | 展示表单页面 |
| POST | `/login` | 登录表单处理 |
| GET | `/api/user` | 用户 API 示例 |
| GET | `/api/user/<username>` | 根据用户名获取用户信息 |

## 8. 接口测试与验证

### 8.1 查询所有用户

使用 GET 请求查询数据库中的全部用户：

```bash
curl http://127.0.0.1/users
```

### 8.2 新增用户

使用 POST 请求新增用户：

```bash
curl -X POST http://127.0.0.1/users \
-H "Content-Type: application/json" \
-d '{"username":"Jack","age":23}'
```

### 8.3 修改用户信息

使用 PUT 请求修改指定用户的信息：

```bash
curl -X PUT http://127.0.0.1/users/1 \
-H "Content-Type: application/json" \
-d '{"username":"Jack","age":25}'
```

### 8.4 删除用户

使用 DELETE 请求删除指定用户：

```bash
curl -X DELETE http://127.0.0.1/users/1
```

注意：以上修改和删除操作会真实改变数据库数据，请使用测试用户 ID，不要误操作已有数据。

### 8.5 部署结果验证

查看容器运行状态：

```bash
docker compose ps
```

查看项目 HTTP 接口：

```bash
curl -i http://127.0.0.1/users
```

如果接口正常，将返回 HTTP 成功状态码以及用户数据 JSON。

## 9. 项目实现功能

本项目目前实现了以下功能：

- 使用 Dockerfile 将 Flask 应用构建为 Docker 镜像。
- 使用 Docker Compose 统一编排 Flask、MySQL 和 Nginx 服务。
- 使用 Nginx 实现 HTTP 反向代理。
- 使用 Flask 提供用户数据 REST API。
- 使用 PyMySQL 实现 Flask 与 MySQL 的连接。
- 使用 MySQL 存储用户数据，实现基本 CRUD 操作。
- 使用 MySQL Healthcheck 检查数据库健康状态。
- 使用 depends_on 控制 Flask 服务在 MySQL 健康后启动。
- 编写 Shell 部署脚本，实现配置检查、镜像构建、服务启动、状态检查和 HTTP 接口重试验证。
- 使用 Git 管理项目代码，并上传至 GitHub。

## 10. 数据持久化

项目使用 Docker 数据卷保存 MySQL 数据：

```yaml
volumes:
  mysql-data:
    external: true
```

MySQL 容器使用该数据卷存储数据库文件，避免容器重新创建后数据库数据随容器一起丢失。

只要数据卷没有被删除，数据库数据就可以在重新创建容器后继续使用。

## 11. 安全与注意事项

- 数据库密码通过项目根目录下的 `.env` 文件配置。
- `.env` 已加入 `.gitignore`，避免将真实密码提交到 GitHub。
- Flask 通过环境变量读取数据库连接信息，避免在代码中硬编码数据库密码。
- 项目部署依赖 Docker 网络 `my-network` 和外部数据卷 `mysql-data`。
- 首次部署前需要准备对应的 Docker 网络、数据卷和环境变量。
- 不要执行删除数据库数据卷的操作，以免造成数据丢失。

