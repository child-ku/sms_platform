<template>
  <div class="sms-application-container">
    <el-card class="sms-application-card">
      <template #header>
        <div class="card-header">
          <span>短信发送应用管理</span>
          <el-button type="primary" @click="handleAdd">添加应用</el-button>
          <el-button type="primary" @click="dialogVisible = true">测试弹窗</el-button>
        </div>
      </template>
      <el-form :model="searchForm" inline class="search-form">
        <el-form-item label="应用名称">
          <el-input v-model="searchForm.name" placeholder="请输入应用名称"></el-input>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态">
            <el-option label="启用" value="1"></el-option>
            <el-option label="禁用" value="0"></el-option>
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">搜索</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
      <el-table :data="applicationList" border stripe>
        <el-table-column prop="id" label="ID" width="80"></el-table-column>
        <el-table-column prop="name" label="应用名称"></el-table-column>
        <el-table-column prop="appKey" label="应用密钥"></el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="scope">
              <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
                {{ scope.row.status === 1 ? '启用' : '禁用' }}
              </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间"></el-table-column>
        <el-table-column label="操作" width="200">
          <template #default>
              <el-button type="text" @click="handleEdit">编辑</el-button>
              <el-button type="text" @click="handleDelete">删除</el-button>
              <el-button type="text" @click="handleStats">统计</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-pagination
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="pagination.page"
        :page-sizes="[10, 20, 50, 100]"
        :page-size="pagination.pageSize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="pagination.total"
        style="margin-top: 20px; text-align: right;"
      ></el-pagination>
    </el-card>

    <!-- 添加/编辑应用对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="500px" append-to-body style="z-index: 9999;">
      <el-form :model="applicationForm" :rules="applicationRules" ref="applicationFormRef" label-width="100px">
        <el-form-item label="应用名称" prop="name">
          <el-input v-model="applicationForm.name" placeholder="请输入应用名称"></el-input>
        </el-form-item>
        <el-form-item label="应用密钥" prop="appKey">
          <el-input v-model="applicationForm.appKey" placeholder="请输入应用密钥"></el-input>
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="applicationForm.status" placeholder="请选择状态">
            <el-option label="启用" value="1"></el-option>
            <el-option label="禁用" value="0"></el-option>
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSave">确定</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 查询统计对话框 -->
    <el-dialog :title="'短信发送统计 - ' + selectedApplicationName" :visible.sync="statsDialogVisible" width="800px" append-to-body style="z-index: 9999;">
      <el-form :model="statsForm" inline class="search-form">
        <el-form-item label="应用名称">
          <el-select v-model="statsForm.applicationId" placeholder="请选择应用" @change="handleApplicationChange" style="width: 200px;">
            <el-option v-for="app in applicationList" :key="app.id" :label="app.name" :value="app.id"></el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="日期范围">
          <el-date-picker
            v-model="statsForm.dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            style="width: 300px;"
          ></el-date-picker>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleQueryStats">查询</el-button>
          <el-button @click="handleResetStats">重置</el-button>
        </el-form-item>
      </el-form>
      <div class="stats-tabs">
        <el-tabs v-model="activeTab" type="border-card">
          <el-tab-pane label="每日发送量" name="dailyStats">
            <el-table :data="dailyStatsList" border stripe>
              <el-table-column prop="date" label="日期" width="120"></el-table-column>
              <el-table-column prop="sendCount" label="发送量"></el-table-column>
              <el-table-column label="操作" width="120">
                <template #default="scope">
                  <el-button type="text" @click="handleViewDetails(scope.row.date)">查看明细</el-button>
                </template>
              </el-table-column>
            </el-table>
            <div class="chart-container">
              <div id="dailyStatsChart" style="width: 100%; height: 400px;"></div>
            </div>
          </el-tab-pane>
          <el-tab-pane label="发送明细" name="sendDetails">
            <el-table :data="sendDetailsList" border stripe>
              <el-table-column prop="id" label="ID" width="80"></el-table-column>
              <el-table-column prop="phone" label="手机号码"></el-table-column>
              <el-table-column prop="content" label="短信内容"></el-table-column>
              <el-table-column prop="status" label="状态" width="100">
                <template #default="scope">
                  <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
                    {{ scope.row.status === 1 ? '成功' : '失败' }}
                  </el-tag>
                </template>
              </el-table-column>
              <el-table-column prop="sendTime" label="发送时间"></el-table-column>
            </el-table>
            <el-pagination
              @size-change="handleDetailsSizeChange"
              @current-change="handleDetailsCurrentChange"
              :current-page="detailsPagination.page"
              :page-sizes="[10, 20, 50, 100]"
              :page-size="detailsPagination.pageSize"
              layout="total, sizes, prev, pager, next, jumper"
              :total="detailsPagination.total"
              style="margin-top: 20px; text-align: right;"
            ></el-pagination>
          </el-tab-pane>
        </el-tabs>
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, watch } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog, ElTabs, ElTabPane, ElDatePicker } from 'element-plus'
import type { FormInstance } from 'element-plus'
import * as echarts from 'echarts'

// 模拟数据
const applicationList = ref([
  { id: 1, name: '用户注册通知', appKey: 'APP_KEY_001', status: 1, createTime: '2023-01-01 12:00:00' },
  { id: 2, name: '订单状态提醒', appKey: 'APP_KEY_002', status: 0, createTime: '2023-01-02 14:00:00' }
])

// 定义每日统计类型
interface DailyStats {
  date: string;
  sendCount: number;
}

// 定义发送明细类型
interface SendDetail {
  id: number;
  phone: string;
  content: string;
  status: number;
  sendTime: string;
}

// 查询统计相关数据
const statsDialogVisible = ref(false)
const selectedApplicationName = ref('')
const activeTab = ref('dailyStats')
const statsForm = reactive({
  applicationId: '',
  dateRange: [] as Date[]
})
const dailyStatsList = ref<DailyStats[]>([])
const sendDetailsList = ref<SendDetail[]>([])
const detailsPagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 曲线图实例
let statsChart: echarts.ECharts | null = null

// 模拟每日发送量数据
const mockDailyStats = [
  { date: '2023-06-01', sendCount: 120 },
  { date: '2023-06-02', sendCount: 180 },
  { date: '2023-06-03', sendCount: 150 },
  { date: '2023-06-04', sendCount: 210 },
  { date: '2023-06-05', sendCount: 190 },
  { date: '2023-06-06', sendCount: 230 },
  { date: '2023-06-07', sendCount: 250 }
]

// 模拟发送明细数据
const mockSendDetails = [
  { id: 1, phone: '13800138000', content: '您的注册验证码是：123456，有效期5分钟。', status: 1, sendTime: '2023-06-01 09:12:34' },
  { id: 2, phone: '13900139000', content: '您的订单已发货，快递单号：SF1234567890。', status: 1, sendTime: '2023-06-01 10:45:21' },
  { id: 3, phone: '13700137000', content: '您的密码已重置，请使用新密码登录。', status: 0, sendTime: '2023-06-01 14:30:12' },
  { id: 4, phone: '13600136000', content: '您的账户余额不足，请及时充值。', status: 1, sendTime: '2023-06-02 08:22:56' },
  { id: 5, phone: '13500135000', content: '您的订单已签收，感谢您的购买。', status: 1, sendTime: '2023-06-02 16:15:33' },
  { id: 6, phone: '13400134000', content: '您的验证码是：654321，有效期5分钟。', status: 1, sendTime: '2023-06-03 11:08:45' },
  { id: 7, phone: '13300133000', content: '您的快递已到达，请及时取件。', status: 1, sendTime: '2023-06-03 15:30:21' },
  { id: 8, phone: '13200132000', content: '您的账户已解冻，请正常使用。', status: 1, sendTime: '2023-06-04 09:45:12' },
  { id: 9, phone: '13100131000', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2023-06-04 14:22:33' },
  { id: 10, phone: '13000130000', content: '您的验证码是：112233，有效期5分钟。', status: 0, sendTime: '2023-06-05 10:15:44' },
  { id: 11, phone: '18900189000', content: '您的快递已发出，请注意查收。', status: 1, sendTime: '2023-06-05 16:30:12' },
  { id: 12, phone: '18800188000', content: '您的账户已升级为VIP会员，享受更多特权。', status: 1, sendTime: '2023-06-06 09:22:56' },
  { id: 13, phone: '18700187000', content: '您的订单已发货，快递单号：YT1234567890。', status: 1, sendTime: '2023-06-06 14:45:33' },
  { id: 14, phone: '18600186000', content: '您的验证码是：332211，有效期5分钟。', status: 1, sendTime: '2023-06-07 11:08:45' },
  { id: 15, phone: '18500185000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2023-06-07 15:30:21' }
]

const searchForm = reactive({
  name: '',
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 2
})

// 对话框相关
const dialogVisible = ref(false)
console.log('dialogVisible initialized as', dialogVisible.value)
const dialogTitle = ref('')
const applicationFormRef = ref<FormInstance>()

// 应用表单数据
const applicationForm = reactive({
  id: 0,
  name: '',
  appKey: '',
  status: '1'
})

// 表单验证规则
const applicationRules = reactive({
  name: [
    { required: true, message: '请输入应用名称', trigger: 'blur' },
    { min: 2, max: 50, message: '应用名称长度在 2 到 50 个字符', trigger: 'blur' }
  ],
  appKey: [
    { required: true, message: '请输入应用密钥', trigger: 'blur' }
  ],
  status: [
    { required: true, message: '请选择状态', trigger: 'change' }
  ]
})

// 获取当前时间
const getCurrentTime = () => {
  const now = new Date()
  return now.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
    hour12: false
  }).replace(/\//g, '-')
}

// 打开统计对话框
const handleStats = (row: any) => {
  selectedApplicationName.value = row.name
  statsForm.applicationId = row.id
  statsDialogVisible.value = true
  // 默认查询最近7天的数据
  const endDate = new Date()
  const startDate = new Date()
  startDate.setDate(endDate.getDate() - 6)
  statsForm.dateRange = [startDate, endDate]
  // 初始化曲线图
  initStatsChart()
  // 加载模拟数据
  loadMockStatsData()
}

// 处理应用选择变化
const handleApplicationChange = () => {
  const app = applicationList.value.find(app => app.id === parseInt(statsForm.applicationId))
  selectedApplicationName.value = app ? app.name : ''
}

// 查询统计数据
const handleQueryStats = () => {
  // 这里应该调用后端接口获取实际数据
  ElMessage.info('查询功能待实现，当前使用模拟数据')
  loadMockStatsData()
}

// 重置查询条件
const handleResetStats = () => {
  statsForm.applicationId = ''
  statsForm.dateRange = []
  selectedApplicationName.value = ''
  dailyStatsList.value = []
  sendDetailsList.value = []
  detailsPagination.total = 0
  if (statsChart) {
    statsChart.clear()
  }
}

// 查看发送明细
const handleViewDetails = (date: string) => {
  activeTab.value = 'sendDetails'
  // 这里应该根据日期筛选发送明细数据
  sendDetailsList.value = mockSendDetails.filter(item => item.sendTime.startsWith(date))
  detailsPagination.total = sendDetailsList.value.length
  detailsPagination.page = 1
}

// 发送明细分页处理
const handleDetailsSizeChange = (val: number) => {
  detailsPagination.pageSize = val
}

const handleDetailsCurrentChange = (val: number) => {
  detailsPagination.page = val
}

// 初始化曲线图
const initStatsChart = () => {
  if (statsChart) {
    return
  }
  const chartDom = document.getElementById('dailyStatsChart')
  if (chartDom) {
    statsChart = echarts.init(chartDom)
  }
}

// 加载模拟统计数据
const loadMockStatsData = () => {
  dailyStatsList.value = mockDailyStats
  // 更新曲线图
  updateStatsChart()
}

// 更新曲线图
const updateStatsChart = () => {
  if (!statsChart) {
    return
  }
  const option = {
    title: {
      text: '每日短信发送量统计',
      left: 'center'
    },
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['发送量'],
      bottom: 10
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '10%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: dailyStatsList.value.map(item => item.date)
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        name: '发送量',
        type: 'line',
        stack: 'Total',
        data: dailyStatsList.value.map(item => item.sendCount),
        smooth: true,
        lineStyle: {
          width: 3
        },
        itemStyle: {
          radius: 6
        }
      }
    ]
  }
  statsChart.setOption(option)
}

// 监听对话框可见性变化，处理曲线图的初始化和销毁
watch(statsDialogVisible, (newValue) => {
  if (newValue) {
    // 对话框打开时初始化曲线图
    initStatsChart()
    // 监听窗口大小变化，调整图表
    window.addEventListener('resize', handleResize)
  } else {
    // 对话框关闭时销毁曲线图
    if (statsChart) {
      statsChart.dispose()
      statsChart = null
    }
    // 移除窗口大小变化监听
    window.removeEventListener('resize', handleResize)
  }
})

// 处理窗口大小变化
const handleResize = () => {
  if (statsChart) {
    statsChart.resize()
  }
}

// 打开添加应用对话框
const handleAdd = () => {
  console.log('handleAdd called')
  dialogTitle.value = '添加应用'
  // 重置表单
  applicationForm.id = 0
  applicationForm.name = ''
  applicationForm.appKey = ''
  applicationForm.status = '1'
  dialogVisible.value = true
  console.log('dialogVisible set to', dialogVisible.value)
}

// 打开编辑应用对话框
const handleEdit = (row: any) => {
  dialogTitle.value = '编辑应用'
  // 填充表单数据
  applicationForm.id = row.id
  applicationForm.name = row.name
  applicationForm.appKey = row.appKey
  applicationForm.status = row.status.toString()
  dialogVisible.value = true
}

// 保存应用
const handleSave = () => {
  applicationFormRef.value?.validate((valid) => {
    if (valid) {
      if (applicationForm.id === 0) {
        // 添加应用
        const newApplication = {
          id: Math.max(...applicationList.value.map(p => p.id)) + 1,
          name: applicationForm.name,
          appKey: applicationForm.appKey,
          status: parseInt(applicationForm.status),
          createTime: getCurrentTime()
        }
        applicationList.value.push(newApplication)
        pagination.total = applicationList.value.length
        ElMessage.success('添加应用成功')
      } else {
        // 编辑应用
          const index = applicationList.value.findIndex(p => p.id === applicationForm.id)
          if (index !== -1) {
            // 确保id为number类型
            const existingApp = applicationList.value[index]
            if (existingApp) {
              applicationList.value[index] = {
                id: existingApp.id,
                name: applicationForm.name,
                appKey: applicationForm.appKey,
                status: parseInt(applicationForm.status),
                createTime: existingApp.createTime
              }
              ElMessage.success('编辑应用成功')
            }
          }
      }
      dialogVisible.value = false
    }
  })
}

const handleDelete = () => {
  ElMessage.info('删除应用功能待实现')
}

// 监听对话框可见性变化，清除表单验证
watch(dialogVisible, (newValue) => {
  if (newValue) {
    applicationFormRef.value?.clearValidate()
  }
})

const handleSearch = () => {
  ElMessage.info('搜索功能待实现')
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.status = ''
}

const handleSizeChange = (val: number) => {
  pagination.pageSize = val
}

const handleCurrentChange = (val: number) => {
  pagination.page = val
}
</script>

<style scoped>
.sms-application-container {
  height: 100%;
  overflow: visible;
}

.sms-application-card {
  height: 100%;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  margin-bottom: 20px;
}

.stats-tabs {
  margin-top: 20px;
}

.chart-container {
  margin-top: 20px;
}
</style>