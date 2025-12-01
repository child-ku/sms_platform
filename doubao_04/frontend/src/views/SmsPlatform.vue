<template>
  <div class="sms-platform-container">
    <el-card class="sms-platform-card">
      <template #header>
        <div class="card-header">
          <span>短信平台维护</span>
          <el-button type="primary" @click="handleAdd">添加平台</el-button>
        <el-button @click="dialogVisible = true">测试对话框</el-button>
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

    <!-- 添加/编辑平台对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="500px" append-to-body>
      <el-form :model="platformForm" :rules="platformRules" ref="platformFormRef" label-width="100px">
        <el-form-item label="平台名称" prop="name">
          <el-input v-model="platformForm.name" placeholder="请输入平台名称"></el-input>
        </el-form-item>
        <el-form-item label="API地址" prop="apiUrl">
          <el-input v-model="platformForm.apiUrl" placeholder="请输入API地址"></el-input>
        </el-form-item>
        <el-form-item label="API密钥" prop="apiKey">
          <el-input v-model="platformForm.apiKey" placeholder="请输入API密钥"></el-input>
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="platformForm.status" placeholder="请选择状态">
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
import { ref, reactive, watch, onMounted } from 'vue'
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog, FormInstance } from 'element-plus'
import api from '../utils/api'

// 平台列表数据
const platformList = ref<any[]>([])

// 搜索表单数据
const searchForm = reactive({
  name: '',
  status: ''
})

// 分页数据
const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 加载平台列表
const loadPlatformList = async () => {
  try {
    const params = {
      page: pagination.page,
      page_size: pagination.pageSize,
    }
    
    // 添加搜索参数
    if (searchForm.name) {
      params.name = searchForm.name
    }
    if (searchForm.status !== '') {
      params.status = parseInt(searchForm.status)
    }
    
    const response = await api.get('/sms-platforms', { params })
    platformList.value = response.items
    pagination.total = response.total
  } catch (error) {
    console.error('加载平台列表失败:', error)
    ElMessage.error('加载平台列表失败')
  }
}

// 组件挂载时加载数据
onMounted(() => {
  loadPlatformList()
})

// 对话框相关
const dialogVisible = ref(false)
const dialogTitle = ref('')
const platformFormRef = ref<FormInstance>()

// 平台表单数据
const platformForm = reactive({
  id: 0,
  name: '',
  apiUrl: '',
  apiKey: '',
  status: '1'
})

// 表单验证规则
// 监听dialogVisible变化
watch(dialogVisible, (newValue) => {
  console.log('dialogVisible changed to:', newValue);
});

const platformRules = reactive({
  name: [
    { required: true, message: '请输入平台名称', trigger: 'blur' },
    { min: 2, max: 50, message: '平台名称长度在 2 到 50 个字符', trigger: 'blur' }
  ],
  apiUrl: [
    { required: true, message: '请输入API地址', trigger: 'blur' },
    { pattern: /^https?:\/\/.+/, message: '请输入有效的URL地址', trigger: 'blur' }
  ],
  apiKey: [
    { required: true, message: '请输入API密钥', trigger: 'blur' }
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

// 打开添加平台对话框
const handleAdd = () => {
  console.log('handleAdd called')
  dialogTitle.value = '添加平台'
  // 重置表单
  platformForm.id = 0
  platformForm.name = ''
  platformForm.apiUrl = ''
  platformForm.apiKey = ''
  platformForm.status = '1'
  // 清除表单验证
  // 移除resetFields调用，可能是问题所在
  // platformFormRef.value?.resetFields()
  dialogVisible.value = true
  console.log('dialogVisible set to:', dialogVisible.value)
}

// 打开编辑平台对话框
const handleEdit = (row: any) => {
  dialogTitle.value = '编辑平台'
  // 填充表单数据
  platformForm.id = row.id
  platformForm.name = row.name
  platformForm.apiUrl = row.apiUrl
  platformForm.apiKey = row.apiKey
  platformForm.status = row.status.toString()
  // 清除表单验证
  platformFormRef.value?.clearValidate()
  dialogVisible.value = true
}

// 保存平台
const handleSave = async () => {
  platformFormRef.value?.validate(async (valid) => {
    if (valid) {
      try {
        const formData = {
          name: platformForm.name,
          api_url: platformForm.apiUrl,
          api_key: platformForm.apiKey,
          status: parseInt(platformForm.status),
        }
        
        if (platformForm.id === 0) {
          // 添加平台
          await api.post('/sms-platforms', formData)
          ElMessage.success('添加平台成功')
        } else {
          // 编辑平台
          await api.put(`/sms-platforms/${platformForm.id}`, formData)
          ElMessage.success('编辑平台成功')
        }
        
        dialogVisible.value = false
        loadPlatformList() // 保存成功后重新加载列表
      } catch (error) {
        console.error('保存平台失败:', error)
        ElMessage.error('保存平台失败')
      }
    }
  })
}

// 删除平台
const handleDelete = async (row: any) => {
  try {
    await api.delete(`/sms-platforms/${row.id}`)
    ElMessage.success('删除平台成功')
    loadPlatformList() // 删除成功后重新加载列表
  } catch (error) {
    console.error('删除平台失败:', error)
    ElMessage.error('删除平台失败')
  }
}

// 搜索平台
const handleSearch = () => {
  pagination.page = 1 // 搜索后回到第一页
  loadPlatformList()
}

// 重置搜索
const handleReset = () => {
  searchForm.name = ''
  searchForm.status = ''
  pagination.page = 1 // 重置后回到第一页
  loadPlatformList()
}

// 分页大小变化
const handleSizeChange = (val: number) => {
  pagination.pageSize = val
  pagination.page = 1 // 分页大小变化后回到第一页
  loadPlatformList()
}

// 当前页变化
const handleCurrentChange = (val: number) => {
  pagination.page = val
  loadPlatformList()
}
</script>

<style scoped>
.sms-platform-container {
  height: 100%;
}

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