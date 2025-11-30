<template>
  <el-card class="sms-template-card">
    <template #header>
      <div class="card-header">
        <span>短信模板维护</span>
        <el-button type="primary" @click="handleAdd">添加模板</el-button>
      </div>
    </template>
    <el-form :model="searchForm" inline class="search-form">
      <el-form-item label="模板名称">
        <el-input v-model="searchForm.name" placeholder="请输入模板名称"></el-input>
      </el-form-item>
      <el-form-item label="模板类型">
        <el-select v-model="searchForm.type" placeholder="请选择模板类型">
          <el-option label="验证码" value="1"></el-option>
          <el-option label="通知" value="2"></el-option>
          <el-option label="营销" value="3"></el-option>
        </el-select>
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
    <el-table :data="templateList" border stripe>
      <el-table-column prop="id" label="ID" width="80"></el-table-column>
      <el-table-column prop="name" label="模板名称"></el-table-column>
      <el-table-column prop="type" label="模板类型" width="120">
        <template #default="scope">
          <el-tag>{{ scope.row.type === 1 ? '验证码' : scope.row.type === 2 ? '通知' : '营销' }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="content" label="模板内容" show-overflow-tooltip></el-table-column>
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
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage } from 'element-plus'

// 模拟数据
const templateList = ref([
  { id: 1, name: '登录验证码', type: 1, content: '您的登录验证码是：{code}，有效期5分钟。', status: 1, createTime: '2023-01-01 10:00:00' },
  { id: 2, name: '注册通知', type: 2, content: '您已成功注册短信发送平台，账号：{username}，密码：{password}。', status: 1, createTime: '2023-01-02 11:00:00' },
  { id: 3, name: '营销活动', type: 3, content: '尊敬的用户，我们推出了新的短信套餐，详情请查看官网。', status: 0, createTime: '2023-01-03 14:00:00' }
])

const searchForm = reactive({
  name: '',
  type: '',
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 3
})

const handleAdd = () => {
  ElMessage.info('添加模板功能待实现')
}

const handleEdit = (row: any) => {
  ElMessage.info('编辑模板功能待实现')
}

const handleDelete = (row: any) => {
  ElMessage.info('删除模板功能待实现')
}

const handleSearch = () => {
  ElMessage.info('搜索功能待实现')
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.type = ''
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
.sms-template-card {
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