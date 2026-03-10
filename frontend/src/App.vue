<template>
  <div class="app-container">
    <el-card class="box-card">
      <template #header>
        <div class="card-header">
          <span class="title">量化交易系统控制台 (趋势跟踪+平均回归)</span>
          <el-tag :type="status.is_running ? 'success' : 'info'" effect="dark">
            {{ status.is_running ? '运行中' : '已停止' }}
          </el-tag>
        </div>
      </template>
      
      <el-form :model="form" label-width="140px" class="settings-form">
        <el-alert
          title="安全提示：API Key 仅保存在本地后端内存中，刷新重启后失效。"
          type="warning"
          show-icon
          style="margin-bottom: 20px;"
        />
        
        <el-form-item label="Binance API Key">
          <el-input v-model="form.apiKey" placeholder="输入币安 API Key" show-password></el-input>
        </el-form-item>
        <el-form-item label="Secret Key">
          <el-input v-model="form.secret" placeholder="输入币安 Secret Key" show-password></el-input>
        </el-form-item>
        <el-form-item label="交易对">
          <el-input v-model="form.symbol" placeholder="例如: BTC/USDT"></el-input>
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="saveSettings">保存配置</el-button>
          <el-button type="success" @click="startBot" :disabled="status.is_running">启动实盘机器人</el-button>
          <el-button type="danger" @click="stopBot" :disabled="!status.is_running">停止机器人</el-button>
        </el-form-item>
      </el-form>

      <el-divider>运行日志 & 风控状态</el-divider>
      <div class="logs-container">
        <div v-for="(log, index) in status.logs" :key="index" class="log-item">
          <span class="time">[{{ new Date().toLocaleTimeString() }}]</span> {{ log }}
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const form = ref({
  apiKey: '',
  secret: '',
  symbol: 'BTC/USDT'
})

const status = ref({
  is_running: false,
  logs: []
})

let timer = null

const fetchStatus = async () => {
  try {
    const res = await axios.get('http://127.0.0.1:8000/api/status')
    status.value = res.data
  } catch (error) {
    console.error("无法连接到后端")
  }
}

const saveSettings = async () => {
  if (!form.value.apiKey || !form.value.secret) {
    ElMessage.warning('请填写完整的 API Key 和 Secret')
    return
  }
  try {
    await axios.post('http://127.0.0.1:8000/api/settings', form.value)
    ElMessage.success('配置保存成功')
    fetchStatus()
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

const startBot = async () => {
  try {
    await axios.post('http://127.0.0.1:8000/api/start')
    ElMessage.success('机器人已启动')
    fetchStatus()
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '启动失败，请检查API Key')
  }
}

const stopBot = async () => {
  try {
    await axios.post('http://127.0.0.1:8000/api/stop')
    ElMessage.warning('机器人已停止')
    fetchStatus()
  } catch (error) {
    ElMessage.error('停止失败')
  }
}

onMounted(() => {
  fetchStatus()
  timer = setInterval(fetchStatus, 3000)
})

onUnmounted(() => {
  if (timer) clearInterval(timer)
})
</script>

<style scoped>
.app-container {
  padding: 40px 20px;
  max-width: 800px;
  margin: 0 auto;
  font-family: 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', '微软雅黑', Arial, sans-serif;
}
.box-card {
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0,0,0,0.05);
}
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.title {
  font-size: 18px;
  font-weight: bold;
  color: #303133;
}
.settings-form {
  margin-top: 20px;
}
.logs-container {
  height: 250px;
  overflow-y: auto;
  background: #1e1e1e;
  color: #a9b7c6;
  padding: 15px;
  border-radius: 8px;
  font-family: 'Consolas', 'Monaco', monospace;
  font-size: 13px;
  line-height: 1.6;
}
.log-item {
  margin-bottom: 4px;
}
.time {
  color: #629755;
  margin-right: 8px;
}
</style>
