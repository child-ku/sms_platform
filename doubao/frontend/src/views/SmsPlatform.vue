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

  <!-- 添加/编辑平台弹窗 -->
  <el-dialog v-model="dialogVisible" title="{{ dialogTitle }}" width="500px">
    <el-form :model="formData" :rules="rules" ref="formRef" label-width="100px">
      <el-form-item label="平台名称" prop="name">
        <el-input v-model="formData.name" placeholder="请输入平台名称"></el-input>
      </el-form-item>
      <el-form-item label="API地址" prop="apiUrl">
        <el-input v-model="formData.apiUrl" placeholder="请输入API地址"></el-input>
      </el-form-item>
      <el-form-item label="API密钥" prop="apiKey">
        <el-input v-model="formData.apiKey" placeholder="请输入API密钥"></el-input>
      </el-form-item>
      <el-form-item label="状态" prop="status">
        <el-select v-model="formData.status" placeholder="请选择状态">
          <el-option label="启用" :value="1"></el-option>
          <el-option label="禁用" :value="0"></el-option>
        </el-select>
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="dialogVisible = false">取消</el-button>
      <el-button type="primary" @click="handleSubmit">确定</el-button>
    </template>
  </el-dialog>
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

// 弹窗相关
const dialogVisible = ref(false)
const dialogTitle = ref('添加平台')
const formRef = ref<InstanceType<typeof ElForm>>()
const formData = reactive({
  id: 0,
  name: '',
  apiUrl: '',
  apiKey: '',
  status: 1
})

// 表单验证规则
const rules = ref({
  name: [
    { required: true, message: '请输入平台名称', trigger: 'blur' }
  ],
  apiUrl: [
    { required: true, message: '请输入API地址', trigger: 'blur' },
    { type: 'url', message: '请输入有效的URL地址', trigger: 'blur' }
  ],
  apiKey: [
    { required: true, message: '请输入API密钥', trigger: 'blur' }
  ],
  status: [
    { required: true, message: '请选择状态', trigger: 'change' }
  ]
})

const handleAdd = () => {
  dialogTitle.value = '添加平台'
  formData.id = 0
  formData.name = ''
  formData.apiUrl = ''
  formData.apiKey = ''
  formData.status = 1
  dialogVisible.value = true
}

const handleEdit = (row: any) => {
  dialogTitle.value = '编辑平台'
  formData.id = row.id
  formData.name = row.name
  formData.apiUrl = row.apiUrl
  formData.apiKey = row.apiKey
  formData.status = row.status
  dialogVisible.value = true
}

const handleDelete = (row: any) => {
  if (confirm(`确定要删除平台 "${row.name}" 吗？`)) {
    const index = platformList.value.findIndex(item => item.id === row.id)
    if (index !== -1) {
      platformList.value.splice(index, 1)
      pagination.total = platformList.value.length
      ElMessage.success('删除成功')
    }
  }
}

const handleSubmit = () => {
  if (!formRef.value) return
  formRef.value.validate((valid) => {
    if (valid) {
      if (formData.id === 0) {
        // 添加平台
        const newId = Math.max(...platformList.value.map(item => item.id), 0) + 1
        const now = new Date()
        const createTime = `${now.getFullYear()}-${(now.getMonth() + 1).toString().padStart(2, '0')}-${now.getDate().toString().padStart(2, '0')} ${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}`
        platformList.value.push({
          id: newId,
          name: formData.name,
          apiUrl: formData.apiUrl,
          apiKey: formData.apiKey,
          status: formData.status,
          createTime: createTime
        })
        pagination.total = platformList.value.length
        ElMessage.success('添加成功')
      } else {
        // 编辑平台
        const index = platformList.value.findIndex(item => item.id === formData.id)
        if (index !== -1) {
          platformList.value[index].name = formData.name
          platformList.value[index].apiUrl = formData.apiUrl
          platformList.value[index].apiKey = formData.apiKey
          platformList.value[index].status = formData.status
          ElMessage.success('编辑成功')
        }
      }
      dialogVisible.value = false
    } else {
      ElMessage.error('请填写完整信息')
    }
  })
}

const handleSearch = () => {
  let filteredList = [...platformList.value]
  if (searchForm.name) {
    filteredList = filteredList.filter(item => item.name.includes(searchForm.name))
  }
  if (searchForm.status !== '') {
    filteredList = filteredList.filter(item => item.status === parseInt(searchForm.status))
  }
  pagination.total = filteredList.length
  pagination.page = 1
  ElMessage.success(`搜索到 ${filteredList.length} 条记录`)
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