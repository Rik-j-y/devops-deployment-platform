#!/bin/bash

set -e

echo "=================="
echo "开始执行项目部署"
echo "=================="

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_DIR"

echo "检查 Docker Compose 配置..."
docker compose config -q

echo "开始构建 Flask 镜像..."
docker compose build flask

echo "开始启动项目服务..."
docker compose up -d

echo "检查项目服务状态..."
docker compose ps

echo "检查项目 HTTP 接口..."
success=0
for i in {1..10}
do
	if curl -fsS http://127.0.0.1/users; then
		echo ""
		echo "HTTP 接口检查成功！"
		success=1
		break
	fi

	echo "第$i次检查失败，等待3秒..."
	sleep 3
done

if [ "$success" -ne 1 ]; then
	echo "HTTP 接口检查失败，部署未完成！"
	exit 1
fi

echo ""
echo "项目部署完成"
