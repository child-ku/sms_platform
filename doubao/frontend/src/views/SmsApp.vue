<template>
  <el-card class="sms-app-card">
    <template #header>
      <div class="card-header">
        <span>发送应用管理</span>
        <el-button type="primary" @click="handleAdd">添加应用</el-button>
      </div>
    </template>
    <el-form :model="searchForm" inline class="search-form">
      <el-form-item label="应用名称">
        <el-input v-model="searchForm.name" placeholder="请输入应用名称"></el-input>
      </el-form-item>
      <el-form-item label="所属平台">
        <el-select v-model="searchForm.platformId" placeholder="请选择所属平台">
          <el-option
            v-for="platform in platformList"
            :key="platform.id"
            :label="platform.name"
            :value="platform.id"
          ></el-option>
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
    <el-table :data="appList" border stripe>
      <el-table-column prop="id" label="ID" width="80"></el-table-column>
      <el-table-column prop="name" label="应用名称"></el-table-column>
      <el-table-column prop="platformName" label="所属平台"></el-table-column>
      <el-table-column prop="appId" label="应用ID"></el-table-column>
      <el-table-column prop="appSecret" label="应用密钥"></el-table-column>
      <el-table-column prop="callbackUrl" label="回调地址"></el-table-column>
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

  <!-- 添加/编辑弹窗 -->
  <el-dialog v-model="dialogVisible" title="{{ dialogTitle }}" width="500px">
    <el-form :model="formData" ref="formRef" label-width="100px">
      <el-form-item label="应用名称" prop="name" :rules="[{ required: true, message: '请输入应用名称', trigger: 'blur' }]">
        <el-input v-model="formData.name" placeholder="请输入应用名称"></el-input>
      </el-form-item>
      <el-form-item label="所属平台" prop="platformId" :rules="[{ required: true, message: '请选择所属平台', trigger: 'change' }]">
        <el-select v-model="formData.platformId" placeholder="请选择所属平台">
          <el-option
            v-for="platform in platformList"
            :key="platform.id"
            :label="platform.name"
            :value="platform.id"
          ></el-option>
        </el-select>
      </el-form-item>
      <el-form-item label="应用ID" prop="appId" :rules="[{ required: true, message: '请输入应用ID', trigger: 'blur' }]">
        <el-input v-model="formData.appId" placeholder="请输入应用ID"></el-input>
      </el-form-item>
      <el-form-item label="应用密钥" prop="appSecret" :rules="[{ required: true, message: '请输入应用密钥', trigger: 'blur' }]">
        <el-input v-model="formData.appSecret" placeholder="请输入应用密钥"></el-input>
      </el-form-item>
      <el-form-item label="回调地址" prop="callbackUrl">
        <el-input v-model="formData.callbackUrl" placeholder="请输入回调地址"></el-input>
      </el-form-item>
      <el-form-item label="状态" prop="status" :rules="[{ required: true, message: '请选择状态', trigger: 'change' }]">
        <el-select v-model="formData.status" placeholder="请选择状态">
          <el-option label="启用" :value="1"></el-option>
          <el-option label="禁用" :value="0"></el-option>
        </el-select>
      </el-form-item>
    </el-form>
    <template #footer>
      <span class="dialog-footer">
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog, ElMessageBox } from 'element-plus'

// 平台列表数据
const platformList = ref([
  { id: 1, name: '阿里云短信' },
  { id: 2, name: '腾讯云短信' }
])

// 应用列表模拟数据
const appList = ref([
  { id: 1, name: '用户注册系统', platformId: 1, platformName: '阿里云短信', appId: 'app2023001', appSecret: 'xxxxxx', callbackUrl: 'https://example.com/callback', status: 1, createTime: '2023-01-01 12:00:00' },
  { id: 2, name: '订单通知系统', platformId: 1, platformName: '阿里云短信', appId: 'app2023002', appSecret: 'yyyyyy', callbackUrl: '', status: 0, createTime: '2023-01-02 14:00:00' },
  { id: 3, name: '物流推送系统', platformId: 2, platformName: '腾讯云短信', appId: 'app2023003', appSecret: 'zzzzzz', callbackUrl: 'https://example.com/sms/callback', status: 1, createTime: '2023-01-03 10:00:00' }
])

const searchForm = reactive({
  name: '',
  platformId: '',
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 3
})

// 弹窗相关
const dialogVisible = ref(false)
const dialogTitle = ref('添加应用')
const formRef = ref<InstanceType<typeof ElForm>>()
const formData = reactive({
  id: 0,
  name: '',
  platformId: 0,
  appId: '',
  appSecret: '',
  callbackUrl: '',
  status: 1
})

const handleAdd = () => {
  dialogTitle.value = '添加应用'
  formData.id = 0
  formData.name = ''
  formData.platformId = 0
  formData.appId = ''
  formData.appSecret = ''
  formData.callbackUrl = ''
  formData.status = 1
  dialogVisible.value = true
}

const handleEdit = (row: any) => {
  dialogTitle.value = '编辑应用'
  formData.id = row.id
  formData.name = row.name
  formData.platformId = row.platformId
  formData.appId = row.appId
  formData.appSecret = row.appSecret
  formData.callbackUrl = row.callbackUrl
  formData.status = row.status
  dialogVisible.value = true
}

const handleDelete = async (row: any) => {
  try {
    await ElMessageBox.confirm(
      '此操作将永久删除该应用, 是否继续?',
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    const index = appList.value.findIndex(item => item.id === row.id)
    if (index > -1) {
      appList.value.splice(index, 1)
      pagination.total = appList.value.length
      ElMessage.success('删除成功!')
    }
  } catch {
    ElMessage.info('已取消删除')
  }
}

const handleSearch = () => {
  // 简单实现搜索功能
  const filteredList = [...appList.value]
  const result = filteredList.filter(item => {
    let match = true
    if (searchForm.name && !item.name.includes(searchForm.name)) {
      match = false
    }
    if (searchForm.platformId !== '' && item.platformId !== Number(searchForm.platformId)) {
      match = false
    }
    if (searchForm.status !== '' && item.status !== Number(searchForm.status)) {
      match = false
    }
    return match
  })
  appList.value = result
  pagination.total = result.length
  pagination.page = 1
  ElMessage.success('搜索完成')
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.platformId = ''
  searchForm.status = ''
  // 恢复原始数据
  appList.value = [
    { id: 1, name: '用户注册系统', platformId: 1, platformName: '阿里云短信', appId: 'app2023001', appSecret: 'xxxxxx', callbackUrl: 'https://example.com/callback', status: 1, createTime: '2023-01-01 12:00:00' },
    { id: 2, name: '订单通知系统', platformId: 1, platformName: '阿里云短信', appId: 'app2023002', appSecret: 'yyyyyy', callbackUrl: '', status: 0, createTime: '2023-01-02 14:00:00' },
    { id: 3, name: '物流推送系统', platformId: 2, platformName: '腾讯云短信', appId: 'app2023003', appSecret: 'zzzzzz', callbackUrl: 'https://example.com/sms/callback', status: 1, createTime: '2023-01-03 10:00:00' }
  ]
  pagination.total = appList.value.length
  pagination.page = 1
}

const handleSizeChange = (val: number) => {
  pagination.pageSize = val
}

const handleCurrentChange = (val: number) => {
  pagination.page = val
}

// 提交表单
const handleSubmit = () => {
  if (!formRef.value) return
  formRef.value.validate((valid) => {
    if (valid) {
      const platform = platformList.value.find(p => p.id === formData.platformId)
      const platformName = platform ? platform.name : ''
      
      if (formData.id === 0) {
        // 添加新应用
        const newId = Math.max(...appList.value.map(item => item.id)) + 1
        const now = new Date()
        const createTime = now.toISOString().slice(0, 19).replace('T', ' ')
        appList.value.push({
          id: newId,
          name: formData.name,
          platformId: formData.platformId,
          platformName: platformName,
          appId: formData.appId,
          appSecret: formData.appSecret,
          callbackUrl: formData.callbackUrl,
          status: formData.status,
          createTime: createTime
        })
        pagination.total = appList.value.length
        ElMessage.success('添加成功')
      } else {
        // 编辑现有应用
        const index = appList.value.findIndex(item => item.id === formData.id)
        if (index > -1) {
          appList.value[index] = {
            ...appList.value[index],
            name: formData.name,
            platformId: formData.platformId,
            platformName: platformName,
            appId: formData.appId,
            appSecret: formData.appSecret,
            callbackUrl: formData.callbackUrl,
            status: formData.status
          }
          ElMessage.success('编辑成功')
        }
      }
      dialogVisible.value = false
    } else {
      ElMessage.error('请填写完整信息')
    }
  })
}
</script>

<style scoped>
.sms-app-card {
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