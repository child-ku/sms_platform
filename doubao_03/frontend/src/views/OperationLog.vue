<template>
  <el-card class="operation-log-card">
    <template #header>
      <div class="card-header">
        <span>操作日志查看</span>
      </div>
    </template>
    <el-form :model="searchForm" inline class="search-form">
      <el-form-item label="操作人">
        <el-input v-model="searchForm.operator" placeholder="请输入操作人"></el-input>
      </el-form-item>
      <el-form-item label="操作类型">
        <el-select v-model="searchForm.type" placeholder="请选择操作类型">
          <el-option label="登录" value="1"></el-option>
          <el-option label="添加" value="2"></el-option>
          <el-option label="编辑" value="3"></el-option>
          <el-option label="删除" value="4"></el-option>
        </el-select>
      </el-form-item>
      <el-form-item label="操作时间">
        <el-date-picker
          v-model="searchForm.dateRange"
          type="daterange"
          range-separator="至"
          start-placeholder="开始日期"
          end-placeholder="结束日期"
        ></el-date-picker>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="handleSearch">搜索</el-button>
        <el-button @click="handleReset">重置</el-button>
      </el-form-item>
    </el-form>
    <el-table :data="logList" border stripe>
      <el-table-column prop="id" label="ID" width="80"></el-table-column>
      <el-table-column prop="operator" label="操作人"></el-table-column>
      <el-table-column prop="type" label="操作类型" width="120">
        <template #default="scope">
          <el-tag>{{ scope.row.type === 1 ? '登录' : scope.row.type === 2 ? '添加' : scope.row.type === 3 ? '编辑' : '删除' }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="description" label="操作描述" show-overflow-tooltip></el-table-column>
      <el-table-column prop="ip" label="操作IP"></el-table-column>
      <el-table-column prop="createTime" label="操作时间"></el-table-column>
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
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElDatePicker, ElMessage } from 'element-plus'

// 模拟数据
const logList = ref([
  { id: 1, operator: 'admin', type: 1, description: '用户admin登录系统', ip: '192.168.1.100', createTime: '2023-01-01 08:30:00' },
  { id: 2, operator: 'admin', type: 2, description: '添加阿里云短信平台', ip: '192.168.1.100', createTime: '2023-01-01 10:00:00' },
  { id: 3, operator: 'admin', type: 3, description: '编辑登录验证码模板', ip: '192.168.1.100', createTime: '2023-01-01 14:00:00' },
  { id: 4, operator: 'user', type: 1, description: '用户user登录系统', ip: '192.168.1.101', createTime: '2023-01-02 09:00:00' }
])

const searchForm = reactive({
  operator: '',
  type: '',
  dateRange: []
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 4
})

const handleSearch = () => {
  ElMessage.info('搜索功能待实现')
}

const handleReset = () => {
  searchForm.operator = ''
  searchForm.type = ''
  searchForm.dateRange = []
}

const handleSizeChange = (val: number) => {
  pagination.pageSize = val
}

const handleCurrentChange = (val: number) => {
  pagination.page = val
}
</script>

<style scoped>
.operation-log-card {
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
</style>