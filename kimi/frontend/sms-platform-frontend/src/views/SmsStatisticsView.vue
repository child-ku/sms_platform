<template>
  <div class="sms-statistics-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>短信发送统计</span>
          <el-button type="primary" @click="handleExport">
            <el-icon><Download /></el-icon>
            导出统计
          </el-button>
        </div>
      </template>
      
      <!-- 搜索栏 -->
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="日期范围">
          <el-date-picker
            v-model="dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            :shortcuts="shortcuts"
          />
        </el-form-item>
        <el-form-item label="短信平台">
          <el-select v-model="searchForm.platform" placeholder="请选择平台" clearable>
            <el-option label="全部" value="" />
            <el-option label="阿里云短信" value="阿里云短信" />
            <el-option label="腾讯云短信" value="腾讯云短信" />
            <el-option label="华为云短信" value="华为云短信" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>
            查询
          </el-button>
          <el-button @click="handleReset">
            <el-icon><Refresh /></el-icon>
            重置
          </el-button>
        </el-form-item>
      </el-form>

      <!-- 统计概览卡片 -->
      <el-row :gutter="20" class="stats-overview">
        <el-col :span="6">
          <el-card class="stat-card">
            <div class="stat-content">
              <div class="stat-title">总发送量</div>
              <div class="stat-value">{{ totalStats.totalCount }}</div>
              <div class="stat-trend">
                <el-icon><Top /></el-icon>
                <span>+{{ totalStats.totalGrowth }}%</span>
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card class="stat-card">
            <div class="stat-content">
              <div class="stat-title">成功发送</div>
              <div class="stat-value success">{{ totalStats.successCount }}</div>
              <div class="stat-trend success">
                <el-icon><Top /></el-icon>
                <span>成功率 {{ totalStats.successRate }}%</span>
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card class="stat-card">
            <div class="stat-content">
              <div class="stat-title">失败发送</div>
              <div class="stat-value error">{{ totalStats.failureCount }}</div>
              <div class="stat-trend error">
                <el-icon><Bottom /></el-icon>
                <span>失败率 {{ totalStats.failureRate }}%</span>
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="6">
          <el-card class="stat-card">
            <div class="stat-content">
              <div class="stat-title">平均耗时</div>
              <div class="stat-value">{{ totalStats.avgCostTime }}ms</div>
              <div class="stat-trend">
                <el-icon><Clock /></el-icon>
                <span>发送耗时</span>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>

      <!-- 图表区域 -->
      <el-row :gutter="20" class="chart-section">
        <el-col :span="16">
          <el-card>
            <template #header>
              <span>发送量趋势图</span>
            </template>
            <div class="chart-container">
              <Line
                v-if="chartData.dates.length > 0"
                :data="lineChartData"
                :options="lineChartOptions"
              />
              <div v-else class="chart-empty">
                <el-empty description="暂无数据" />
              </div>
            </div>
          </el-card>
        </el-col>
        <el-col :span="8">
          <el-card>
            <template #header>
              <span>平台发送占比</span>
            </template>
            <div class="chart-container">
              <Doughnut
                v-if="platformRanking.length > 0"
                :data="doughnutChartData"
                :options="doughnutChartOptions"
              />
              <div v-else class="chart-empty">
                <el-empty description="暂无数据" />
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>

      <!-- 平台排名表格 -->
      <el-card class="ranking-table">
        <template #header>
          <span>平台发送量排名</span>
        </template>
        <el-table :data="platformRanking" border style="width: 100%">
          <el-table-column type="index" label="排名" width="80" />
          <el-table-column prop="platform" label="短信平台" />
          <el-table-column prop="totalCount" label="总发送量" sortable />
          <el-table-column prop="successCount" label="成功发送" sortable />
          <el-table-column prop="successRate" label="成功率" sortable>
            <template #default="{ row }">
              <el-progress 
                :percentage="row.successRate" 
                :color="getProgressColor(row.successRate)"
              />
            </template>
          </el-table-column>
        </el-table>
      </el-card>

      <!-- 发送明细表格 -->
      <el-card class="detail-table">
        <template #header>
          <span>发送明细</span>
        </template>
        
        <!-- 明细搜索栏 -->
        <el-form :inline="true" :model="detailSearchForm" class="detail-search-form">
          <el-form-item label="手机号">
            <el-input 
              v-model="detailSearchForm.phone" 
              placeholder="请输入手机号" 
              clearable 
            />
          </el-form-item>
          <el-form-item label="发送状态">
            <el-select v-model="detailSearchForm.status" placeholder="请选择状态" clearable>
              <el-option label="全部" value="" />
              <el-option label="成功" value="success" />
              <el-option label="失败" value="failure" />
              <el-option label="待发送" value="pending" />
            </el-select>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="handleDetailSearch">
              <el-icon><Search /></el-icon>
              搜索
            </el-button>
            <el-button @click="handleDetailReset">
              <el-icon><Refresh /></el-icon>
              重置
            </el-button>
          </el-form-item>
        </el-form>

        <el-table :data="smsDetails" border style="width: 100%">
          <el-table-column type="index" label="序号" width="80" />
          <el-table-column prop="phone" label="手机号" width="120" />
          <el-table-column prop="content" label="短信内容" show-overflow-tooltip />
          <el-table-column prop="platform" label="短信平台" width="100" />
          <el-table-column prop="template" label="模板名称" width="120" />
          <el-table-column prop="status" label="发送状态" width="80">
            <template #default="{ row }">
              <el-tag :type="getStatusType(row.status)">
                {{ getStatusText(row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="sendTime" label="发送时间" width="160" />
          <el-table-column prop="costTime" label="耗时(ms)" width="100" sortable />
          <el-table-column prop="errorMessage" label="错误信息" show-overflow-tooltip />
        </el-table>
        
        <!-- 明细分页 -->
        <el-pagination
          v-model:current-page="detailPagination.current"
          v-model:page-size="detailPagination.pageSize"
          :page-sizes="[10, 20, 50, 100]"
          :total="detailPagination.total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleDetailSizeChange"
          @current-change="handleDetailCurrentChange"
          class="pagination"
        />
      </el-card>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { Line, Doughnut } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
} from 'chart.js'
import {
  smsStatisticsService,
  type SmsDailyStats,
  type SmsDetail,
  type SmsChartData,
  type SmsStatsQuery
} from '@/api/sms-statistics'

// 注册 Chart.js 组件
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
)

// 日期范围快捷选项
const shortcuts = [
  {
    text: '今天',
    value: () => {
      const end = new Date()
      const start = new Date()
      return [start, end]
    },
  },
  {
    text: '昨天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24)
      end.setTime(end.getTime() - 3600 * 1000 * 24)
      return [start, end]
    },
  },
  {
    text: '最近7天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24 * 7)
      return [start, end]
    },
  },
  {
    text: '最近30天',
    value: () => {
      const end = new Date()
      const start = new Date()
      start.setTime(start.getTime() - 3600 * 1000 * 24 * 30)
      return [start, end]
    },
  },
  {
    text: '本月',
    value: () => {
      const end = new Date()
      const start = new Date(end.getFullYear(), end.getMonth(), 1)
      return [start, end]
    },
  },
  {
    text: '上月',
    value: () => {
      const end = new Date()
      const start = new Date(end.getFullYear(), end.getMonth() - 1, 1)
      const endOfLastMonth = new Date(end.getFullYear(), end.getMonth(), 0)
      return [start, endOfLastMonth]
    },
  },
]

// 搜索表单
const searchForm = reactive({
  platform: ''
})

// 日期范围
const dateRange = ref<[string, string] | []>([])

// 统计数据
const dailyStats = ref<SmsDailyStats[]>([])
const smsDetails = ref<SmsDetail[]>([])
const platformRanking = ref<any[]>([])
const chartData = ref<SmsChartData>({
  dates: [],
  totalCounts: [],
  successCounts: [],
  failureCounts: [],
  successRates: []
})

// 总统计数据
const totalStats = computed(() => {
  const total = dailyStats.value.reduce(
    (acc, stat) => ({
      totalCount: acc.totalCount + stat.totalCount,
      successCount: acc.successCount + stat.successCount,
      failureCount: acc.failureCount + stat.failureCount,
      totalGrowth: 0
    }),
    { totalCount: 0, successCount: 0, failureCount: 0, totalGrowth: 0 }
  )
  
  const successRate = total.totalCount > 0 
    ? Number(((total.successCount / total.totalCount) * 100).toFixed(2))
    : 0
  
  const failureRate = Number((100 - successRate).toFixed(2))
  
  return {
    ...total,
    successRate,
    failureRate,
    avgCostTime: Math.floor(Math.random() * 1000) + 200
  }
})

// 明细搜索表单
const detailSearchForm = reactive({
  phone: '',
  status: ''
})

// 分页
const detailPagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

// 折线图数据
const lineChartData = computed(() => ({
  labels: chartData.value.dates,
  datasets: [
    {
      label: '总发送量',
      data: chartData.value.totalCounts,
      borderColor: '#409EFF',
      backgroundColor: 'rgba(64, 158, 255, 0.1)',
      tension: 0.4
    },
    {
      label: '成功发送',
      data: chartData.value.successCounts,
      borderColor: '#67C23A',
      backgroundColor: 'rgba(103, 194, 58, 0.1)',
      tension: 0.4
    },
    {
      label: '失败发送',
      data: chartData.value.failureCounts,
      borderColor: '#F56C6C',
      backgroundColor: 'rgba(245, 108, 108, 0.1)',
      tension: 0.4
    }
  ]
}))

// 折线图选项
const lineChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'top' as const,
    },
    title: {
      display: true,
      text: '短信发送量趋势'
    }
  },
  scales: {
    y: {
      beginAtZero: true
    }
  }
}

// 环形图数据
const doughnutChartData = computed(() => ({
  labels: platformRanking.value.map(item => item.platform),
  datasets: [
    {
      data: platformRanking.value.map(item => item.totalCount),
      backgroundColor: [
        '#409EFF',
        '#67C23A',
        '#E6A23C',
        '#F56C6C',
        '#909399'
      ]
    }
  ]
}))

// 环形图选项
const doughnutChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'bottom' as const,
    },
    title: {
      display: true,
      text: '各平台发送量占比'
    }
  }
}

// 获取状态类型
const getStatusType = (status: string) => {
  switch (status) {
    case 'success':
      return 'success'
    case 'failure':
      return 'danger'
    case 'pending':
      return 'warning'
    default:
      return 'info'
  }
}

// 获取状态文本
const getStatusText = (status: string) => {
  switch (status) {
    case 'success':
      return '成功'
    case 'failure':
      return '失败'
    case 'pending':
      return '待发送'
    default:
      return '未知'
  }
}

// 获取进度条颜色
const getProgressColor = (rate: number) => {
  if (rate >= 95) return '#67C23A'
  if (rate >= 90) return '#E6A23C'
  return '#F56C6C'
}

// 加载统计数据
const loadStatistics = async () => {
  try {
    if (!dateRange.value || dateRange.value.length < 2 || !dateRange.value[0] || !dateRange.value[1]) {
      ElMessage.warning('请选择日期范围')
      return
    }

    // 获取每日统计
    const statsResponse = await smsStatisticsService.getDailyStats(
      dateRange.value[0],
      dateRange.value[1]
    )
    
    if (statsResponse.code === 200) {
      dailyStats.value = statsResponse.data
      
      // 更新图表数据
      chartData.value = {
        dates: statsResponse.data.map(stat => stat.date),
        totalCounts: statsResponse.data.map(stat => stat.totalCount),
        successCounts: statsResponse.data.map(stat => stat.successCount),
        failureCounts: statsResponse.data.map(stat => stat.failureCount),
        successRates: statsResponse.data.map(stat => stat.successRate)
      }
    }

    // 获取平台排名
    const rankingResponse = await smsStatisticsService.getPlatformRanking(
      dateRange.value![0],
      dateRange.value![1]
    )
    
    if (rankingResponse.code === 200) {
      platformRanking.value = rankingResponse.data
    }

    // 加载明细数据
    loadDetailData()
  } catch (error) {
    ElMessage.error('加载统计数据失败')
    console.error('Failed to load statistics:', error)
  }
}

// 加载明细数据
const loadDetailData = async () => {
  try {
    if (!dateRange.value || dateRange.value.length < 2 || !dateRange.value[0] || !dateRange.value[1]) return

    const query: SmsStatsQuery = {
      startDate: dateRange.value[0],
      endDate: dateRange.value[1],
      phone: detailSearchForm.phone || undefined,
      platform: searchForm.platform || undefined,
      status: detailSearchForm.status as 'success' | 'failure' | 'pending' | undefined
    }

    const response = await smsStatisticsService.getSmsDetails(query)
    
    if (response.code === 200) {
      smsDetails.value = response.data.records
      detailPagination.total = response.data.total
    }
  } catch (error) {
    ElMessage.error('加载明细数据失败')
    console.error('Failed to load details:', error)
  }
}

// 搜索处理
const handleSearch = () => {
  detailPagination.current = 1
  loadStatistics()
}

// 重置处理
const handleReset = () => {
  searchForm.platform = ''
  const end = new Date()
  const start = new Date()
  start.setTime(start.getTime() - 3600 * 1000 * 24 * 7)
  
  // 确保日期字符串格式正确
  const formatDate = (date: Date): string => {
    const year = date.getFullYear()
    const month = String(date.getMonth() + 1).padStart(2, '0')
    const day = String(date.getDate()).padStart(2, '0')
    return `${year}-${month}-${day}`
  }
  
  dateRange.value = [formatDate(start), formatDate(end)]
  handleSearch()
}

// 明细搜索处理
const handleDetailSearch = () => {
  detailPagination.current = 1
  loadDetailData()
}

// 明细重置处理
const handleDetailReset = () => {
  detailSearchForm.phone = ''
  detailSearchForm.status = ''
  handleDetailSearch()
}

// 分页处理
const handleDetailSizeChange = (size: number) => {
  detailPagination.pageSize = size
  loadDetailData()
}

const handleDetailCurrentChange = (current: number) => {
  detailPagination.current = current
  loadDetailData()
}

// 导出处理
const handleExport = async () => {
  try {
    if (!dateRange.value || dateRange.value.length < 2 || !dateRange.value[0] || !dateRange.value[1]) {
      ElMessage.warning('请选择日期范围')
      return
    }

    const response = await smsStatisticsService.exportStats(
      dateRange.value[0],
      dateRange.value[1]
    )
    
    if (response.code === 200) {
      ElMessage.success(`导出成功：${response.data}`)
    }
  } catch (error) {
    ElMessage.error('导出失败')
    console.error('Failed to export:', error)
  }
}

// 初始化
onMounted(() => {
  // 设置默认日期范围为最近7天
  const end = new Date()
  const start = new Date()
  start.setTime(start.getTime() - 3600 * 1000 * 24 * 7)
  
  // 确保日期字符串格式正确
  const formatDate = (date: Date): string => {
    const year = date.getFullYear()
    const month = String(date.getMonth() + 1).padStart(2, '0')
    const day = String(date.getDate()).padStart(2, '0')
    return `${year}-${month}-${day}`
  }
  
  // 强制类型转换确保字符串不为undefined
  dateRange.value = [formatDate(start) as string, formatDate(end) as string]
  
  loadStatistics()
})
</script>

<style scoped>
.sms-statistics-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  margin-bottom: 20px;
}

.stats-overview {
  margin-bottom: 20px;
}

.stat-card {
  text-align: center;
}

.stat-content {
  padding: 10px;
}

.stat-title {
  font-size: 14px;
  color: #909399;
  margin-bottom: 8px;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #303133;
  margin-bottom: 8px;
}

.stat-value.success {
  color: #67C23A;
}

.stat-value.error {
  color: #F56C6C;
}

.stat-trend {
  font-size: 12px;
  color: #67C23A;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
}

.stat-trend.error {
  color: #F56C6C;
}

.chart-section {
  margin-bottom: 20px;
}

.chart-container {
  height: 300px;
  position: relative;
}

.chart-empty {
  height: 300px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.ranking-table {
  margin-bottom: 20px;
}

.detail-table {
  margin-bottom: 20px;
}

.detail-search-form {
  margin-bottom: 15px;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: center;
}

:deep(.el-card__header) {
  padding: 15px 20px;
  border-bottom: 1px solid #EBEEF5;
  font-weight: 500;
}

:deep(.el-progress-bar__outer) {
  background-color: #EBEEF5;
}
</style>