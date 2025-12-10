<template>
  <el-card class="sms-platform-card">
    <template #header>
      <div class="card-header">
        <span>短信平台维护</span>
        <el-button type="primary" @click="handleAdd">添加平台</el-button>
      </div>
    </template>
    
    <!-- 平台与应用切换标签 -->
    <el-tabs v-model="activeTab" @tab-change="handleTabChange" style="margin-bottom: 20px">
      <el-tab-pane label="短信平台" name="platform">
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
          <el-table-column prop="apiKey" label="API密钥">
            <template #default="scope">
              <span v-if="!showApiKey">{{ scope.row.apiKey.substring(0, 4) }}****************{{ scope.row.apiKey.slice(-4) }}</span>
              <span v-else>{{ scope.row.apiKey }}</span>
              <el-button type="text" @click="showApiKey = !showApiKey" size="small">
                {{ showApiKey ? '隐藏' : '查看' }}
              </el-button>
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
          <el-table-column label="操作" width="220">
            <template #default="scope">
              <el-button type="text" @click="handleEdit(scope.row)">编辑</el-button>
              <el-button type="text" @click="handleDelete(scope.row)">删除</el-button>
              <el-button type="text" @click="handleViewApps(scope.row)">查看应用</el-button>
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
      </el-tab-pane>
      <el-tab-pane label="发送应用" name="app" :disabled="!currentPlatform">
        <div class="app-header">
          <span>{{ currentPlatform?.name }} - 发送应用管理</span>
          <el-button type="primary" @click="handleAddApp">添加应用</el-button>
        </div>
        <el-table :data="currentAppList" border stripe>
          <el-table-column prop="id" label="ID" width="80"></el-table-column>
          <el-table-column prop="appName" label="应用名称"></el-table-column>
          <el-table-column prop="appId" label="应用ID"></el-table-column>
          <el-table-column prop="appSecret" label="应用密钥">
            <template #default="scope">
              <span v-if="!showAppSecret">{{ scope.row.appSecret.substring(0, 4) }}****************{{ scope.row.appSecret.slice(-4) }}</span>
              <span v-else>{{ scope.row.appSecret }}</span>
              <el-button type="text" @click="showAppSecret = !showAppSecret" size="small">
                {{ showAppSecret ? '隐藏' : '查看' }}
              </el-button>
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
              <el-button type="text" @click="handleEditApp(scope.row)">编辑</el-button>
              <el-button type="text" @click="handleDeleteApp(scope.row)">删除</el-button>
              <el-button type="text" @click="handleTestApp(scope.row)">测试连通性</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
    </el-tabs>
  </el-card>

  <!-- 添加/编辑平台弹窗 -->
  <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
    <el-form :model="formData" ref="formRef" :rules="formRules" label-width="100px">
      <el-form-item label="平台名称" prop="name">
        <el-input v-model="formData.name" placeholder="请输入平台名称"></el-input>
      </el-form-item>
      <el-form-item label="API地址" prop="apiUrl">
        <el-input v-model="formData.apiUrl" placeholder="请输入API地址"></el-input>
      </el-form-item>
      <el-form-item label="API密钥" prop="apiKey">
        <el-input v-model="formData.apiKey" placeholder="请输入API密钥"></el-input>
      </el-form-item>
      <el-form-item label="签名前缀" prop="signPrefix">
        <el-input v-model="formData.signPrefix" placeholder="请输入短信签名前缀，如【我的平台】"></el-input>
      </el-form-item>
      <el-form-item label="模板地址" prop="templateUrl">
        <el-input v-model="formData.templateUrl" placeholder="请输入模板管理后台地址"></el-input>
      </el-form-item>
      <el-form-item label="备注信息" prop="remark">
        <el-input type="textarea" v-model="formData.remark" placeholder="请输入备注信息" :rows="3"></el-input>
      </el-form-item>
      <el-form-item label="状态" prop="status">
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

  <!-- 添加/编辑应用弹窗 -->
  <el-dialog v-model="appDialogVisible" :title="appDialogTitle" width="500px">
    <el-form :model="appFormData" ref="appFormRef" :rules="appFormRules" label-width="100px">
      <el-form-item label="应用名称" prop="appName">
        <el-input v-model="appFormData.appName" placeholder="请输入应用名称"></el-input>
      </el-form-item>
      <el-form-item label="应用ID" prop="appId">
        <el-input v-model="appFormData.appId" placeholder="请输入应用ID"></el-input>
      </el-form-item>
      <el-form-item label="应用密钥" prop="appSecret">
        <el-input v-model="appFormData.appSecret" placeholder="请输入应用密钥"></el-input>
      </el-form-item>
      <el-form-item label="状态" prop="status">
        <el-select v-model="appFormData.status" placeholder="请选择状态">
          <el-option label="启用" :value="1"></el-option>
          <el-option label="禁用" :value="0"></el-option>
        </el-select>
      </el-form-item>
    </el-form>
    <template #footer>
      <span class="dialog-footer">
        <el-button @click="appDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleAppSubmit">确定</el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog, FormRules, ElTabs, ElTabPane, ElMessageBox } from 'element-plus'

// 定义发送应用数据类型
interface SmsApp {
  id: number
  platformId: number
  appName: string
  appId: string
  appSecret: string
  status: number
  createTime: string
}

// 定义平台数据类型
interface Platform {
  id: number
  name: string
  apiUrl: string
  apiKey: string
  signPrefix: string
  templateUrl: string
  remark: string
  status: number
  createTime: string
}

// 模拟平台数据
const platformList = ref<Platform[]>([
  { id: 1, name: '阿里云短信', apiUrl: 'https://dysmsapi.aliyuncs.com', apiKey: 'LTAI5t7894BCDEFGHIJK', signPrefix: '【我的平台】', templateUrl: 'https://dysms.console.aliyun.com/', remark: '阿里云官方短信服务', status: 1, createTime: '2023-01-01 12:00:00' },
  { id: 2, name: '腾讯云短信', apiUrl: 'https://sms.tencentcloudapi.com', apiKey: 'AKID1234567890abcdefghij', signPrefix: '【通知中心】', templateUrl: 'https://console.cloud.tencent.com/smsv2', remark: '腾讯云短信平台', status: 0, createTime: '2023-01-02 14:00:00' }
])

// 模拟应用数据
const appList = ref<SmsApp[]>([
  { id: 1, platformId: 1, appName: '用户注册', appId: 'APP2023001', appSecret: 'abcdefghijklmnop', status: 1, createTime: '2023-01-01 12:30:00' },
  { id: 2, platformId: 1, appName: '密码重置', appId: 'APP2023002', appSecret: 'qrstuvwxyz123456', status: 1, createTime: '2023-01-01 13:00:00' },
  { id: 3, platformId: 2, appName: '订单通知', appId: 'TX2023001', appSecret: '987654321zyxwvuts', status: 0, createTime: '2023-01-02 14:30:00' }
])

const activeTab = ref('platform')
const currentPlatform = ref<Platform | null>(null)
const showApiKey = ref(false)
const showAppSecret = ref(false)

// 当前平台的应用列表
const currentAppList = computed(() => {
  if (!currentPlatform.value) return []
  return appList.value.filter(app => app.platformId === currentPlatform.value?.id)
})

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
  signPrefix: '',
  templateUrl: '',
  remark: '',
  status: 1
})

// 表单校验规则
const formRules: FormRules = {
  name: [
    { required: true, message: '请输入平台名称', trigger: 'blur' }
  ],
  apiUrl: [
    { required: true, message: '请输入API地址', trigger: 'blur' },
    { type: 'url', message: '请输入正确的URL格式', trigger: 'blur' }
  ],
  apiKey: [
    { required: true, message: '请输入API密钥', trigger: 'blur' }
  ],
  signPrefix: [
    { required: true, message: '请输入签名前缀', trigger: 'blur' }
  ],
  templateUrl: [
    { type: 'url', message: '请输入正确的URL格式', trigger: 'blur' }
  ],
  status: [
    { required: true, message: '请选择状态', trigger: 'change' }
  ]
}

const handleAdd = () => {
  dialogTitle.value = '添加平台'
  formData.id = 0
  formData.name = ''
  formData.apiUrl = ''
  formData.apiKey = ''
  formData.signPrefix = ''
  formData.templateUrl = ''
  formData.remark = ''
  formData.status = 1
  dialogVisible.value = true
}

const handleEdit = (row: any) => {
  dialogTitle.value = '编辑平台'
  formData.id = row.id
  formData.name = row.name
  formData.apiUrl = row.apiUrl
  formData.apiKey = row.apiKey
  formData.signPrefix = row.signPrefix
  formData.templateUrl = row.templateUrl
  formData.remark = row.remark
  formData.status = row.status
  dialogVisible.value = true
}

const handleDelete = (row: any) => {
  if (confirm(`确定要删除平台"${row.name}"吗？`)) {
    const index = platformList.value.findIndex(item => item.id === row.id)
    if (index !== -1) {
      platformList.value.splice(index, 1)
      pagination.total = platformList.value.length
      ElMessage.success('删除成功')
    }
  }
}

// 提交表单
const handleSubmit = () => {
  if (!formRef.value) return
  formRef.value.validate((valid) => {
    if (valid) {
      if (formData.id === 0) {
        // 添加平台
        const newId = Math.max(...platformList.value.map(item => item.id), 0) + 1
        const newPlatform = {
          id: newId,
          name: formData.name,
          apiUrl: formData.apiUrl,
          apiKey: formData.apiKey,
          signPrefix: formData.signPrefix,
          templateUrl: formData.templateUrl,
          remark: formData.remark,
          status: formData.status,
          createTime: new Date().toLocaleString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).replace(/\//g, '-')
        }
        platformList.value.push(newPlatform)
        pagination.total = platformList.value.length
        ElMessage.success('添加成功')
      } else {
        // 编辑平台
        const index = platformList.value.findIndex(item => item.id === formData.id)
        if (index !== -1) {
          platformList.value[index] = {
            ...platformList.value[index],
            name: formData.name,
            apiUrl: formData.apiUrl,
            apiKey: formData.apiKey,
            signPrefix: formData.signPrefix,
            templateUrl: formData.templateUrl,
            remark: formData.remark,
            status: formData.status
          }
          ElMessage.success('编辑成功')
        }
      }
      dialogVisible.value = false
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
  
  // 这里应该是后端接口搜索，前端暂时模拟
  pagination.total = filteredList.length
  pagination.page = 1
  ElMessage.success(`搜索到 ${filteredList.length} 条数据`)
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.status = ''
}

const handleViewApps = (row: Platform) => {
  currentPlatform.value = row
  activeTab.value = 'app'
}

const handleTabChange = (tabName: string) => {
  if (tabName === 'platform') {
    currentPlatform.value = null
  }
}

// 应用弹窗相关
const appDialogVisible = ref(false)
const appDialogTitle = ref('添加应用')
const appFormRef = ref<InstanceType<typeof ElForm>>()
const appFormData = reactive({
  id: 0,
  platformId: 0,
  appName: '',
  appId: '',
  appSecret: '',
  status: 1
})

// 应用表单校验规则
const appFormRules: FormRules = {
  appName: [
    { required: true, message: '请输入应用名称', trigger: 'blur' }
  ],
  appId: [
    { required: true, message: '请输入应用ID', trigger: 'blur' }
  ],
  appSecret: [
    { required: true, message: '请输入应用密钥', trigger: 'blur' }
  ],
  status: [
    { required: true, message: '请选择状态', trigger: 'change' }
  ]
}

const handleAddApp = () => {
  if (!currentPlatform.value) return
  appDialogTitle.value = '添加应用'
  appFormData.id = 0
  appFormData.platformId = currentPlatform.value.id
  appFormData.appName = ''
  appFormData.appId = ''
  appFormData.appSecret = ''
  appFormData.status = 1
  appDialogVisible.value = true
}

const handleEditApp = (row: SmsApp) => {
  appDialogTitle.value = '编辑应用'
  appFormData.id = row.id
  appFormData.platformId = row.platformId
  appFormData.appName = row.appName
  appFormData.appId = row.appId
  appFormData.appSecret = row.appSecret
  appFormData.status = row.status
  appDialogVisible.value = true
}

const handleDeleteApp = (row: SmsApp) => {
  ElMessageBox.confirm(
    `确定要删除应用"${row.appName}"吗？`,
    '提示',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(() => {
    const index = appList.value.findIndex(item => item.id === row.id)
    if (index !== -1) {
      appList.value.splice(index, 1)
      ElMessage.success('删除成功')
    }
  }).catch(() => {
    ElMessage.info('已取消删除')
  })
}

const handleTestApp = (row: SmsApp) => {
  ElMessage.info(`正在测试应用【${row.appName}】的连通性...`)
  // 模拟接口测试
  setTimeout(() => {
    ElMessage.success(`应用【${row.appName}】连通性测试成功！`)
  }, 1500)
}

// 提交应用表单
const handleAppSubmit = () => {
  if (!appFormRef.value) return
  appFormRef.value.validate((valid) => {
    if (valid) {
      if (appFormData.id === 0) {
        // 添加应用
        const newId = Math.max(...appList.value.map(item => item.id), 0) + 1
        const newApp = {
          id: newId,
          platformId: appFormData.platformId,
          appName: appFormData.appName,
          appId: appFormData.appId,
          appSecret: appFormData.appSecret,
          status: appFormData.status,
          createTime: new Date().toLocaleString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', second: '2-digit' }).replace(/\//g, '-')
        }
        appList.value.push(newApp)
        ElMessage.success('应用添加成功')
      } else {
        // 编辑应用
        const index = appList.value.findIndex(item => item.id === appFormData.id)
        if (index !== -1) {
          appList.value[index] = {
            ...appList.value[index],
            appName: appFormData.appName,
            appId: appFormData.appId,
            appSecret: appFormData.appSecret,
            status: appFormData.status
          }
          ElMessage.success('应用编辑成功')
        }
      }
      appDialogVisible.value = false
    }
  })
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

.dialog-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.app-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
</style>