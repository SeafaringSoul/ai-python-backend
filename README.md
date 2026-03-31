# AI Community Python Backend

S2 AI 动态数据接收和处理服务

## 快速开始

```bash
cp .env.example .env
# 填写 .env 中的环境变量
make install
make run
```

## 命令

| 命令 | 说明 |
|------|------|
| `make run` | 启动开发服务器 |
| `make install` | 安装依赖 |
| `make install-dev` | 安装开发依赖 |
| `make test` | 运行测试 |
| `make lint` | 检查代码规范 |
| `make format` | 格式化代码 |
| `make key` | 生成 API Key |

## 项目结构

- `app/api/` — 路由层
- `app/core/` — 配置、日志、响应工具
- `app/db/` — 数据库连接
- `app/middleware/` — 中间件
- `app/models/` — Pydantic schemas
- `app/services/` — 业务逻辑
- `app/worker/` — 定时任务
# ai-python-backend
