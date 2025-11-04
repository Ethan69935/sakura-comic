# 樱花漫画直播平台部署指南

## 项目简介

樱花漫画直播平台是一个基于Flask和Vue.js开发的视频点播和直播平台，支持用户注册登录、视频点播、评论、收藏以及直播功能。

## 系统要求

- Docker 和 Docker Compose
- Node.js (用于前端开发)
- Python 3.8+ (用于本地开发)

## 部署步骤

### 1. 克隆项目

```bash
git clone https://github.com/your-username/sakura-comic.git
cd sakura-comic
```

### 2. 启动后端服务

```bash
cd sakura-comic-flask-main

# 启动数据库和后端服务
docker-compose up -d

# 创建数据库表
docker-compose exec web python create_tables.py

# 创建直播表
docker-compose exec web python create_live_table.py

# 创建直播密钥
docker-compose exec web python create_stream_key.py
```

### 3. 启动直播服务

```bash
# 启动RTMP服务器
cd docker
docker-compose -f docker-compose.rtmd.yml up -d
```

### 4. 启动前端服务

```bash
cd ../sakura-comic-vue-main

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 5. 访问应用

- 前端应用：http://localhost:3000
- 后端API：http://localhost:5000
- RTMP推流地址：rtmp://localhost:1935/live/{STREAM_KEY}
- HLS播放地址：http://localhost:8080/hls/{STREAM_KEY}.m3u8

## 功能说明

### 用户功能

- 用户注册和登录
- 浏览视频内容
- 视频搜索
- 视频详情查看
- 视频评论
- 视频收藏
- 个人中心

### 直播功能

- 用户可以获取直播推流密钥
- 支持RTMP协议推流
- 支持HLS协议播放
- 直播流认证

## 开发说明

### 后端

- 使用Flask框架
- 使用SQLAlchemy ORM
- 使用MySQL数据库
- 支持RESTful API

### 前端

- 使用Vue 3
- 使用Vue Router进行路由管理
- 使用Axios进行HTTP请求
- 使用Element Plus UI组件库

## 数据库结构

主要数据表：

- sakura_user：用户表
- sakura_movtype：视频类型表
- sakura_movinfo：视频信息表
- sakura_movdetail：视频详情表
- sakura_comment：评论表
- sakura_user_collection：用户收藏表
- sakura_live_session：直播会话表

## 直播功能实现

直播功能使用Nginx-RTMP模块实现：

1. 用户通过API获取推流密钥
2. 使用OBS等推流软件向RTMP服务器推流
3. RTMP服务器将流转码为HLS格式
4. 前端通过HLS协议播放直播流

## 故障排除

### 数据库连接问题

确保MySQL容器正常运行：
```bash
docker-compose ps
```

### 直播推流问题

1. 确保RTMP服务器正常运行
2. 检查推流密钥是否有效
3. 确认防火墙设置允许1935和8080端口

### 前端无法访问后端

1. 检查后端服务是否正常运行
2. 确认API地址配置正确
3. 检查CORS设置

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 发起Pull Request

## 许可证

MIT License
