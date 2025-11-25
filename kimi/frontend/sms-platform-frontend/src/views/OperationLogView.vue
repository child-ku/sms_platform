<template>
  <div class="operation-log-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>操作日志查看</span>
        </div>
      </template>
      
      <!-- 搜索栏 -->
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="操作类型">
          <el-select v-model="searchForm.operationType" placeholder="请选择操作类型">
            <el-option label="全部" value="" />
            <el-option label="登录" value="login" />
            <el-option label="新增" value="add" />
            <el-option label="编辑" value="edit" />
            <el-option label="删除" value="delete" />
            <el-option label="启用/禁用" value="toggle" />
          </el-select>
        </el-form-item>
        <el-form-item label="操作用户">
          <el-input v-model="searchForm.username" placeholder="请输入操作用户" />
        </el-form-item>
        <el-form-item label="操作时间">
          <el-date-picker
            v-model="searchForm.dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="handleReset">
            <el-icon><Refresh /></el-icon>
            重置
          </el-button>
        </el-form-item>
      </el-form>
      
      <!-- 数据表格 -->
      <el-table :data="logList" border style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="operationType" label="操作类型" width="100">
          <template #default="{ row }">
            <el-tag :type="getOperationTypeTag(row.operationType)">
              {{ getOperationTypeLabel(row.operationType) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="username" label="操作用户" width="120" />
        <el-table-column prop="module" label="操作模块" width="120" />
        <el-table-column prop="description" label="操作描述" show-overflow-tooltip />
        <el-table-column prop="ip" label="IP地址" width="120" />
        <el-table-column prop="userAgent" label="用户代理" show-overflow-tooltip />
        <el-table-column prop="status" label="操作状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'success' ? 'success' : 'danger'">
              {{ row.status === 'success' ? '成功' : '失败' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createdAt" label="操作时间" width="160" />
      </el-table>
      
      <!-- 分页 -->
      <el-pagination
        v-model:current-page="pagination.current"
        v-model:page-size="pagination.pageSize"
        :page-sizes="[10, 20, 50, 100]"
        :total="pagination.total"
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        class="pagination"
      />
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'

interface OperationLog {
  id: number
  operationType: 'login' | 'add' | 'edit' | 'delete' | 'toggle'
  username: string
  module: string
  description: string
  ip: string
  userAgent: string
  status: 'success' | 'failed'
  createdAt: string
}

const searchForm = reactive({
  operationType: '',
  username: '',
  dateRange: [] as string[]
})

const logList = ref<OperationLog[]>([])

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

// 模拟数据
const mockData: OperationLog[] = [
  {
    id: 1,
    operationType: 'login',
    username: 'admin',
    module: '用户登录',
    description: '用户 admin 登录系统',
    ip: '192.168.1.100',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    status: 'success',
    createdAt: '2024-01-25 09:00:00'
  },
  {
    id: 2,
    operationType: 'add',
    username: 'admin',
    module: '短信平台管理',
    description: '新增短信平台：阿里云短信',
    ip: '192.168.1.100',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    status: 'success',
    createdAt: '2024-01-25 10:30:00'
  },
  {
    id: 3,
    operationType: 'edit',
    username: 'admin',
    module: '短信模板管理',
    description: '编辑短信模板：注册验证码',
    ip: '192.168.1.100',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    status: 'success',
    createdAt: '2024-01-25 11:15:00'
  },
  {
    id: 4,
    operationType: 'toggle',
    username: 'admin',
    module: '短信模板管理',
    description: '禁用短信模板：活动推广',
    ip: '192.168.1.100',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    status: 'success',
    createdAt: '2024-01-25 14:20:00'
  },
  {
    id: 5,
    operationType: 'delete',
    username: 'admin',
    module: '短信平台管理',
    description: '删除短信平台：测试平台',
    ip: '192.168.1.100',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    status: 'success',
    createdAt: '2024-01-25 15:45:00'
  },
  {
    id: 6,
    operationType: 'login',
    username: 'testuser',
    module: '用户登录',
    description: '用户 testuser 登录系统失败',
    ip: '192.168.1.101',
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    status: 'failed',
    createdAt: '2024-01-25 16:30:00'
  }
]

const getOperationTypeLabel = (type: string) => {
  const typeMap = {
    login: '登录',
    add: '新增',
    edit: '编辑',
    delete: '删除',
    toggle: '启用/禁用'
  }
  return typeMap[type as keyof typeof typeMap] || type
}

const getOperationTypeTag = (type: string) => {
  const tagMap = {
    login: 'primary',
    add: 'success',
    edit: 'warning',
    delete: 'danger',
    toggle: 'info'
  }
  return tagMap[type as keyof typeof tagMap] || 'info'
}

onMounted(() => {
  loadData()
})

const loadData = () => {
  // 模拟API调用
  setTimeout(() => {
    let filteredData = [...mockData]
    
    if (searchForm.operationType) {
      filteredData = filteredData.filter(item => item.operationType === searchForm.operationType)
    }
    
    if (searchForm.username) {
      filteredData = filteredData.filter(item => 
        item.username.toLowerCase().includes(searchForm.username.toLowerCase())
      )
    }
    
    if (searchForm.dateRange && searchForm.dateRange.length === 2) {
      const startDate = new Date(searchForm.dateRange[0])
      const endDate = new Date(searchForm.dateRange[1])
      filteredData = filteredData.filter(item => {
        const itemDate = new Date(item.createdAt)
        return itemDate >= startDate && itemDate <= endDate
      })
    }
    
    logList.value = filteredData
    pagination.total = filteredData.length
  }, 500)
}

const handleSearch = () => {
  pagination.current = 1
  loadData()
}

const handleReset = () => {
  searchForm.operationType = ''
  searchForm.username = ''
  searchForm.dateRange = []
  handleSearch()
}

const handleSizeChange = (val: number) => {
  pagination.pageSize = val
  loadData()
}

const handleCurrentChange = (val: number) => {
  pagination.current = val
  loadData()
}
</script>

<style scoped>
.operation-log-container {
  width: 100%;
  padding: 20px;
  margin: 0;
  box-sizing: border-box;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  margin-bottom: 20px;
}

.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>