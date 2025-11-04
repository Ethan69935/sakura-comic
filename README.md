# 樱花漫画直播平台

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Vue](https://img.shields.io/badge/vue-3.x-green.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue.svg)

一个基于Flask和Vue.js开发的视频点播和直播平台，支持用户注册登录、视频点播、评论、收藏以及直播功能。

## 功能特点

- 🎬 视频点播系统
- 💬 评论互动系统
- 👤 用户管理系统
- 📺 直播推流系统
- 🔍 视频搜索功能
- 📱 响应式设计

## 技术栈

### 后端
- Flask
- SQLAlchemy
- MySQL
- Docker
- Nginx-RTMP

### 前端
- Vue 3
- Vue Router
- Axios
- Element Plus

## 快速开始

### 使用Docker Compose部署

```bash
# 克隆项目
git clone https://github.com/your-username/sakura-comic.git
cd sakura-comic

# 启动后端服务
cd sakura-comic-flask-main
docker-compose up -d

# 创建数据库表
docker-compose exec web python create_tables.py
docker-compose exec web python create_live_table.py

# 启动直播服务
cd docker
docker-compose -f docker-compose.rtmd.yml up -d

# 启动前端
cd ../../sakura-comic-vue-main
npm install
npm run dev
```

### 访问应用

- 前端应用：http://localhost:3000
- 后端API：http://localhost:5000
- RTMP推流地址：rtmp://localhost:1935/live/{STREAM_KEY}
- HLS播放地址：http://localhost:8080/hls/{STREAM_KEY}.m3u8

## 项目结构

```
sakura-comic/
├── sakura-comic-flask-main/   # 后端Flask应用
│   ├── app/                   # 应用核心代码
│   ├── config/                # 配置文件
│   ├── docker/                # Docker配置
│   └── requirements.txt       # Python依赖
├── sakura-comic-vue-main/     # 前端Vue应用
│   ├── src/                   # 源代码
│   ├── public/                # 静态资源
│   └── package.json           # Node.js依赖
└── 从0到1搭建直播视频平台教程/ # 直播功能参考教程
```

## 直播功能

本项目实现了完整的直播功能：

1. 用户可以获取直播推流密钥
2. 支持RTMP协议推流
3. 支持HLS协议播放
4. 直播流认证

### 使用OBS推流

1. 在OBS中设置推流地址：`rtmp://localhost:1935/live`
2. 设置推流密钥：从应用中获取的STREAM_KEY
3. 开始推流

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License
