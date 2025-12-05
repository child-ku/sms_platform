<template>
  <div class="sms-statistics-container">
    <!-- 查询区域 -->
    <div class="search-bar">
      <el-form :inline="true" :model="searchForm" class="demo-form-inline">
        <el-form-item label="日期范围">
          <el-date-picker
            v-model="searchForm.dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onQuery">查询</el-button>
          <el-button @click="onReset">重置</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 统计图表 -->
    <div class="chart-container">
      <div class="chart-title">每日短信发送量趋势</div>
      <div id="sendVolumeChart" style="width: 100%; height: 400px;"></div>
    </div>

    <!-- 每日统计列表 -->
    <div class="statistics-list">
      <div class="list-title">每日发送量统计</div>
      <el-table :data="dailyStatistics" border stripe>
        <el-table-column prop="date" label="日期" />
        <el-table-column prop="totalCount" label="总发送量" />
        <el-table-column prop="successCount" label="成功量" />
        <el-table-column prop="failCount" label="失败量" />
        <el-table-column prop="successRate" label="成功率" :formatter="formatSuccessRate" />
        <el-table-column label="操作">
          <template #default="scope">
            <el-button size="small" @click="viewDetail(scope.row.date)">查看明细</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <!-- 短信明细弹窗 -->
    <el-dialog v-model="detailDialogVisible" title="短信发送明细" width="80%">
      <el-table :data="smsDetails" border stripe>
        <el-table-column prop="id" label="ID" />
        <el-table-column prop="phoneNumber" label="手机号" />
        <el-table-column prop="content" label="短信内容" show-overflow-tooltip />
        <el-table-column prop="status" label="状态">
        <template #default="scope">
          <span :style="{ color: scope.row.status === 1 ? 'green' : 'red' }">
            {{ scope.row.status === 1 ? '成功' : '失败' }}
          </span>
        </template>
      </el-table-column>
        <el-table-column prop="sendTime" label="发送时间" />
        <el-table-column prop="operator" label="操作者" />
      </el-table>
      <el-pagination
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="detailPage.pageNum"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="detailPage.pageSize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="detailPage.total"
      />
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import * as echarts from 'echarts'
import type { ECharts } from 'echarts'
import { ElMessage } from 'element-plus'

// 查询表单
const searchForm = ref({
  dateRange: [] as string[]
})

// 每日统计数据
const dailyStatistics = ref([
  { date: '2025-05-20', totalCount: 120, successCount: 115, failCount: 5, successRate: 0.9583 },
  { date: '2025-05-21', totalCount: 156, successCount: 152, failCount: 4, successRate: 0.9744 },
  { date: '2025-05-22', totalCount: 98, successCount: 96, failCount: 2, successRate: 0.9796 },
  { date: '2025-05-23', totalCount: 205, successCount: 201, failCount: 4, successRate: 0.9805 },
  { date: '2025-05-24', totalCount: 180, successCount: 176, failCount: 4, successRate: 0.9778 },
  { date: '2025-05-25', totalCount: 165, successCount: 162, failCount: 3, successRate: 0.9818 },
  { date: '2025-05-26', totalCount: 142, successCount: 139, failCount: 3, successRate: 0.9789 }
])

// 弹窗相关
const detailDialogVisible = ref(false)
const currentDetailDate = ref('')
const smsDetails = ref([
  { id: 1, phoneNumber: '13800138000', content: '您的验证码是：123456', status: 1, sendTime: '2025-05-20 09:23:45', operator: 'admin' },
  { id: 2, phoneNumber: '13800138001', content: '您的验证码是：654321', status: 1, sendTime: '2025-05-20 09:25:12', operator: 'admin' },
  { id: 3, phoneNumber: '13800138002', content: '您的订单已发货', status: 0, sendTime: '2025-05-20 10:12:34', operator: 'user1' }
])

const detailPage = ref({
  pageNum: 1,
  pageSize: 10,
  total: 3
})

// ECharts实例
let chartInstance: ECharts | null = null

// 格式化成功率
const formatSuccessRate = (row: any) => {
  return `${(row.successRate * 100).toFixed(2)}%`
}



// 查询按钮事件
const onQuery = () => {
  console.log('查询条件:', searchForm.value)
  // 模拟API调用获取统计数据
  fetchDailyStatistics()
}

// 重置按钮事件
const onReset = () => {
  searchForm.value.dateRange = []
}

// 模拟获取每日统计数据
const fetchDailyStatistics = () => {
  // 模拟接口延迟
  setTimeout(() => {
    let mockData = [
      { date: '2025-05-20', totalCount: 120, successCount: 115, failCount: 5, successRate: 0.9583 },
      { date: '2025-05-21', totalCount: 156, successCount: 152, failCount: 4, successRate: 0.9744 },
      { date: '2025-05-22', totalCount: 98, successCount: 96, failCount: 2, successRate: 0.9796 },
      { date: '2025-05-23', totalCount: 205, successCount: 201, failCount: 4, successRate: 0.9805 },
      { date: '2025-05-24', totalCount: 180, successCount: 176, failCount: 4, successRate: 0.9778 },
      { date: '2025-05-25', totalCount: 165, successCount: 162, failCount: 3, successRate: 0.9818 },
      { date: '2025-05-26', totalCount: 142, successCount: 139, failCount: 3, successRate: 0.9789 }
    ]

    // 根据日期范围过滤数据
    if (searchForm.value.dateRange && searchForm.value.dateRange.length === 2) {
      const startDate = new Date(searchForm.value.dateRange[0])
      const endDate = new Date(searchForm.value.dateRange[1])
      mockData = mockData.filter(item => {
        const itemDate = new Date(item.date)
        return itemDate >= startDate && itemDate <= endDate
      })
    }

    dailyStatistics.value = mockData
    updateChart()
    ElMessage.success('统计数据加载成功')
  }, 500)
}

// 查看明细
const viewDetail = (date: string) => {
  currentDetailDate.value = date
  detailDialogVisible.value = true
  // 模拟加载明细数据
  fetchSmsDetails(date)
}

// 模拟获取短信明细数据
const fetchSmsDetails = (date: string) => {
  // 模拟接口延迟
  setTimeout(() => {
    const mockDetails = [
      { id: 1, phoneNumber: '13800138000', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: `${date} 09:23:45`, operator: 'admin' },
      { id: 2, phoneNumber: '13800138001', content: '您的验证码是：654321，有效期5分钟。', status: 1, sendTime: `${date} 09:25:12`, operator: 'admin' },
      { id: 3, phoneNumber: '13800138002', content: '您的订单已发货，快递单号：SF1234567890。', status: 0, sendTime: `${date} 10:12:34`, operator: 'user1' },
      { id: 4, phoneNumber: '13800138003', content: '尊敬的客户，您的账户余额已不足10元，请及时充值。', status: 1, sendTime: `${date} 11:05:47`, operator: 'admin' },
      { id: 5, phoneNumber: '13800138004', content: '【通知】系统将于今晚22:00-24:00进行升级维护，期间暂停服务。', status: 1, sendTime: `${date} 14:30:15`, operator: 'system' }
    ]

    smsDetails.value = mockDetails
    detailPage.value.total = mockDetails.length
    ElMessage.success('明细数据加载成功')
  }, 500)
}

// 分页事件
const handleSizeChange = (val: number) => {
  detailPage.value.pageSize = val
}

const handleCurrentChange = (val: number) => {
  detailPage.value.pageNum = val
}

// 初始化图表
const initChart = () => {
  const chartDom = document.getElementById('sendVolumeChart')
  if (chartDom) {
    chartInstance = echarts.init(chartDom)
    updateChart()
  }
}

// 更新图表数据
const updateChart = () => {
  if (!chartInstance) return

  const dates = dailyStatistics.value.map(item => item.date)
  const totalData = dailyStatistics.value.map(item => item.totalCount)
  const successData = dailyStatistics.value.map(item => item.successCount)

  const option = {
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['总发送量', '成功量']
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: dates
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        name: '总发送量',
        type: 'line',
        data: totalData,
        smooth: true,
        lineStyle: {
          width: 2,
          color: '#5470c6'
        }
      },
      {
        name: '成功量',
        type: 'line',
        data: successData,
        smooth: true,
        lineStyle: {
          width: 2,
          color: '#91cc75'
        }
      }
    ]
  }

  chartInstance.setOption(option)
}

// 自适应窗口大小
const resizeChart = () => {
  chartInstance?.resize()
}

onMounted(() => {
  initChart()
  window.addEventListener('resize', resizeChart)
})

onUnmounted(() => {
  window.removeEventListener('resize', resizeChart)
  chartInstance?.dispose()
})
</script>

<style scoped>
.sms-statistics-container {
  padding: 20px;
  background: #f5f7fa;
  min-height: 100vh;
}

.search-bar {
  background: white;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 20px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.chart-container {
  background: white;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 20px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.chart-title {
  font-size: 16px;
  font-weight: bold;
  margin-bottom: 15px;
  color: #303133;
}

.statistics-list {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.list-title {
  font-size: 16px;
  font-weight: bold;
  margin-bottom: 15px;
  color: #303133;
}
</style>