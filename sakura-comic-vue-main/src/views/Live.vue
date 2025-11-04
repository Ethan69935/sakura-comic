# 在 src/views 文件夹下创建 Live.vue 文件
# 将以下代码复制进去：

<template>
  <div class="live-container">
    <video ref="videoPlayer" controls width="800" height="450"></video>
    <div class="controls">
      <button @click="startLive" class="btn-primary">开始直播</button>
      <button @click="stopLive" class="btn-danger">结束直播</button>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'Live',
  methods: {
    async startLive() {
      try {
        const res = await axios.post('http://localhost:5000/api/live/start')
        this.$refs.videoPlayer.src = res.data.hls
      } catch (error) {
        console.error('启动直播失败:', error)
      }
    },
    async stopLive() {
      try {
        await axios.post('http://localhost:5000/api/live/stop')
        this.$refs.videoPlayer.src = ''
      } catch (error) {
        console.error('停止直播失败:', error)
      }
    }
  }
}
</script>

<style scoped>
.live-container {
  padding: 20px;
  text-align: center;
}
.controls {
  margin-top: 20px;
}
.btn-primary, .btn-danger {
  padding: 10px 20px;
  margin: 0 10px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
.btn-primary {
  background-color: #409EFF;
  color: white;
}
.btn-danger {
  background-color: #F56C6C;
  color: white;
}
</style>
