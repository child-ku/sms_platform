<template>
  <el-card class="dashboard-card">
    <template #header>
      <div class="card-header">
        <span>欢迎使用短信发送平台</span>
      </div>
    </template>
    <div class="dashboard-content">
      <div class="stats-container">
        <el-card class="stat-card">
          <el-descriptions border :column="2">
            <el-descriptions-item label="今日发送短信">1234条</el-descriptions-item>
            <el-descriptions-item label="剩余短信条数">56789条</el-descriptions-item>
            <el-descriptions-item label="活跃平台数量">5个</el-descriptions-item>
            <el-descriptions-item label="今日新增模板">2个</el-descriptions-item>
          </el-descriptions>
        </el-card>
      </div>
      <div class="chart-container">
        <el-card class="chart-card">
          <template #header>
            <span>近7天短信发送趋势</span>
          </template>
          <div class="chart" ref="chartRef"></div>
        </el-card>
      </div>
    </div>
  </el-card>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElCard, ElDescriptions, ElDescriptionsItem, ElIcon } from 'element-plus'
import { Paperclip, Wallet, Monitor, Document } from '@element-plus/icons-vue'

const chartRef = ref<HTMLElement>()

onMounted(() => {
  // 这里可以集成ECharts等图表库来展示数据趋势
})
</script>

<style scoped>
.dashboard-card {
  height: 100%;
}

.dashboard-content {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stats-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.stat-card {
  text-align: center;
}

.chart-container {
  flex: 1;
}

.chart-card {
  height: 100%;
}

.chart {
  height: 300px;
}
</style>