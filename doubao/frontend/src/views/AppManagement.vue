<template>
  <el-card class="app-management-card">
    <template #header>
      <div class="card-header">
        <span>短信发送应用管理</span>
        <el-button type="primary" @click="openAddDialog">添加应用</el-button>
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
    <el-table :data="appList" border stripe>
      <el-table-column prop="id" label="ID" width="80"></el-table-column>
      <el-table-column prop="name" label="应用名称"></el-table-column>
      <el-table-column prop="appKey" label="应用Key"></el-table-column>
      <el-table-column prop="appSecret" label="应用Secret"></el-table-column>
      <el-table-column prop="platformId" label="所属平台">
        <template #default="scope">
          {{ getPlatformName(scope.row.platformId) }}
        </template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="100">
        <template #default="scope">
          <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
            {{ scope.row.status === 1 ? '启用' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="createTime" label="创建时间"></el-table-column>
      <el-table-column label="操作" width="200">
        <template #default="scope">
          <el-button type="text" @click="openEditDialog(scope.row)">编辑</el-button>
          <el-button type="text" @click="handleDelete(scope.row)">删除</el-button>
          <el-button type="text" @click="handleResetSecret(scope.row)">重置密钥</el-button>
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

    <!-- 添加/编辑应用对话框 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
      <el-form :model="formData" ref="formRef" label-width="100px">
        <el-form-item label="应用名称" prop="name">
          <el-input v-model="formData.name" placeholder="请输入应用名称"></el-input>
        </el-form-item>
        <el-form-item label="所属平台" prop="platformId">
          <el-select v-model="formData.platformId" placeholder="请选择所属平台">
            <el-option
              v-for="platform in platformList"
              :key="platform.id"
              :label="platform.name"
              :value="platform.id"
            ></el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-switch v-model="formData.status" active-value="1" inactive-value="0"></el-switch>
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="formData.remark" type="textarea" placeholder="请输入备注信息" :rows="3"></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <div class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">确定</el-button>
        </div>
      </template>
    </el-dialog>
  </el-card>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog, ElSwitch } from 'element-plus'

// 模拟平台数据
const platformList = ref([
  { id: 1, name: '阿里云短信' },
  { id: 2, name: '腾讯云短信' }
])

// 应用列表数据
const appList = ref([
  { id: 1, name: '用户注册系统', appKey: 'APP_001', appSecret: 'xxxxxx', platformId: 1, status: 1, createTime: '2023-01-01 12:00:00', remark: '用户注册验证码发送' },
  { id: 2, name: '订单通知系统', appKey: 'APP_002', appSecret: 'yyyyyy', platformId: 2, status: 1, createTime: '2023-01-02 14:00:00', remark: '订单状态通知短信' },
  { id: 3, name: '密码重置系统', appKey: 'APP_003', appSecret: 'zzzzzz', platformId: 1, status: 0, createTime: '2023-01-03 10:00:00', remark: '密码重置验证码发送' }
])

const searchForm = reactive({
  name: '',
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 3
})

// 对话框相关
const dialogVisible = ref(false)
const dialogTitle = ref('添加应用')
const formRef = ref<InstanceType<typeof ElForm>>()
const formData = reactive({
  id: '',
  name: '',
  platformId: '',
  status: '1',
  remark: ''
})

// 表单验证规则
const rules = {
  name: [
    { required: true, message: '请输入应用名称', trigger: 'blur' }
  ],
  platformId: [
    { required: true, message: '请选择所属平台', trigger: 'change' }
  ]
}

// 获取平台名称
const getPlatformName = (platformId: number) => {
  const platform = platformList.value.find(p => p.id === platformId)
  return platform ? platform.name : '未知平台'
}

// 打开添加对话框
const openAddDialog = () => {
  dialogTitle.value = '添加应用'
  formData.id = ''
  formData.name = ''
  formData.platformId = ''
  formData.status = '1'
  formData.remark = ''
  dialogVisible.value = true
}

// 打开编辑对话框
const openEditDialog = (row: any) => {
  dialogTitle.value = '编辑应用'
  formData.id = row.id
  formData.name = row.name
  formData.platformId = row.platformId
  formData.status = row.status.toString()
  formData.remark = row.remark
  dialogVisible.value = true
}

// 提交表单
const handleSubmit = () => {
  if (!formRef.value) return
  formRef.value.validate((valid) => {
    if (valid) {
      if (formData.id) {
        // 编辑应用
        const index = appList.value.findIndex(item => item.id === formData.id)
        if (index !== -1) {
          appList.value[index] = {
            ...appList.value[index],
            name: formData.name,
            platformId: formData.platformId,
            status: parseInt(formData.status),
            remark: formData.remark
          }
          ElMessage.success('应用编辑成功')
        }
      } else {
        // 添加应用
        const newApp = {
          id: appList.value.length + 1,
          name: formData.name,
          appKey: `APP_${String(appList.value.length + 1).padStart(3, '0')}`,
          appSecret: Math.random().toString(36).slice(-8),
          platformId: formData.platformId,
          status: parseInt(formData.status),
          createTime: new Date().toLocaleString('zh-CN'),
          remark: formData.remark
        }
        appList.value.push(newApp)
        pagination.total = appList.value.length
        ElMessage.success('应用添加成功')
      }
      dialogVisible.value = false
    }
  })
}

// 删除应用
const handleDelete = (row: any) => {
  if (confirm(`确定要删除应用 "${row.name}" 吗？`)) {
    const index = appList.value.findIndex(item => item.id === row.id)
    if (index !== -1) {
      appList.value.splice(index, 1)
      pagination.total = appList.value.length
      ElMessage.success('应用删除成功')
    }
  }
}

// 重置密钥
const handleResetSecret = (row: any) => {
  if (confirm(`确定要重置应用 "${row.name}" 的密钥吗？`)) {
    const index = appList.value.findIndex(item => item.id === row.id)
    if (index !== -1) {
      appList.value[index].appSecret = Math.random().toString(36).slice(-8)
      ElMessage.success('密钥重置成功')
    }
  }
}

// 搜索
const handleSearch = () => {
  ElMessage.info('搜索功能待实现')
}

// 重置搜索
const handleReset = () => {
  searchForm.name = ''
  searchForm.status = ''
}

// 分页相关
const handleSizeChange = (val: number) => {
  pagination.pageSize = val
}

const handleCurrentChange = (val: number) => {
  pagination.page = val
}
</script>

<style scoped>
.app-management-card {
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

.dialog-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}
</style>