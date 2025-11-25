<template>
  <el-card class="sms-platform-card">
    <template #header>
      <div class="card-header">
        <span>短信平台维护</span>
        <el-button type="primary" @click="handleAdd">添加平台</el-button>
      </div>
    </template>
    <el-form :model="searchForm" inline class="search-form">
      <el-form-item label="平台名称">
        <el-input v-model="searchForm.name" placeholder="请输入平台名称"></el-input>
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
    <el-table :data="platformList" border stripe>
      <el-table-column prop="id" label="ID" width="80"></el-table-column>
      <el-table-column prop="name" label="平台名称"></el-table-column>
      <el-table-column prop="apiUrl" label="API地址"></el-table-column>
      <el-table-column prop="apiKey" label="API密钥"></el-table-column>
      <el-table-column prop="status" label="状态" width="100">
        <template #default="scope">
          <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
            {{ scope.row.status === 1 ? '启用' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="createTime" label="创建时间"></el-table-column>
      <el-table-column label="操作" width="150">
        <template #default="scope">
          <el-button type="text" @click="handleEdit(scope.row)">编辑</el-button>
          <el-button type="text" @click="handleDelete(scope.row)">删除</el-button>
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
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog } from 'element-plus'

// 模拟数据
const platformList = ref([
  { id: 1, name: '阿里云短信', apiUrl: 'https://dysmsapi.aliyuncs.com', apiKey: 'xxxxxx', status: 1, createTime: '2023-01-01 12:00:00' },
  { id: 2, name: '腾讯云短信', apiUrl: 'https://sms.tencentcloudapi.com', apiKey: 'yyyyyy', status: 0, createTime: '2023-01-02 14:00:00' }
])

const searchForm = reactive({
  name: '',
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 2
})

const handleAdd = () => {
  ElMessage.info('添加平台功能待实现')
}

const handleEdit = (row: any) => {
  ElMessage.info('编辑平台功能待实现')
}

const handleDelete = (row: any) => {
  ElMessage.info('删除平台功能待实现')
}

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
.sms-platform-card {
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