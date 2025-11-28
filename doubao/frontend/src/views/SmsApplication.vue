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
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, watch } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog, FormInstance } from 'element-plus'

// 模拟数据
const applicationList = ref([
  { id: 1, name: '用户注册通知', appKey: 'APP_KEY_001', status: 1, createTime: '2023-01-01 12:00:00' },
  { id: 2, name: '订单状态提醒', appKey: 'APP_KEY_002', status: 0, createTime: '2023-01-02 14:00:00' }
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
          applicationList.value[index] = {
            ...applicationList.value[index],
            name: applicationForm.name,
            appKey: applicationForm.appKey,
            status: parseInt(applicationForm.status)
          }
          ElMessage.success('编辑应用成功')
        }
      }
      dialogVisible.value = false
    }
  })
}

const handleDelete = (row: any) => {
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
</style>