<template>
  <div class="sms-platform-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>短信发送平台管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增平台
          </el-button>
        </div>
      </template>
      
      <!-- 搜索栏 -->
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="平台名称">
          <el-input v-model="searchForm.name" placeholder="请输入平台名称" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态">
            <el-option label="全部" value="" />
            <el-option label="启用" value="active" />
            <el-option label="禁用" value="inactive" />
          </el-select>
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
      <el-table :data="platformList" border style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="平台名称" />
        <el-table-column prop="apiUrl" label="API地址" />
        <el-table-column prop="apiKey" label="API密钥" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'active' ? 'success' : 'danger'">
              {{ row.status === 'active' ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createdAt" label="创建时间" />
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">
              编辑
            </el-button>
            <el-button 
              :type="row.status === 'active' ? 'danger' : 'success'" 
              size="small" 
              @click="handleToggleStatus(row)"
            >
              {{ row.status === 'active' ? '禁用' : '启用' }}
            </el-button>
            <el-button type="danger" size="small" @click="handleDelete(row)">
              删除
            </el-button>
          </template>
        </el-table-column>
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
    
    <!-- 新增/编辑对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="dialogTitle"
      width="500px"
    >
      <el-form
        ref="platformFormRef"
        :model="platformForm"
        :rules="platformRules"
        label-width="100px"
      >
        <el-form-item label="平台名称" prop="name">
          <el-input v-model="platformForm.name" placeholder="请输入平台名称" />
        </el-form-item>
        <el-form-item label="API地址" prop="apiUrl">
          <el-input v-model="platformForm.apiUrl" placeholder="请输入API地址" />
        </el-form-item>
        <el-form-item label="API密钥" prop="apiKey">
          <el-input v-model="platformForm.apiKey" placeholder="请输入API密钥" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-radio-group v-model="platformForm.status">
            <el-radio value="active">启用</el-radio>
            <el-radio value="inactive">禁用</el-radio>
          </el-radio-group>
        </el-form-item>
      </el-form>
      
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">
          确定
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'

interface Platform {
  id: number
  name: string
  apiUrl: string
  apiKey: string
  status: 'active' | 'inactive'
  createdAt: string
}

const searchForm = reactive({
  name: '',
  status: ''
})

const platformList = ref<Platform[]>([])

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const dialogVisible = ref(false)
const dialogTitle = ref('新增平台')
const submitLoading = ref(false)
const platformFormRef = ref<FormInstance>()

const platformForm = reactive({
  id: 0,
  name: '',
  apiUrl: '',
  apiKey: '',
  status: 'active' as 'active' | 'inactive'
})

const platformRules: FormRules = {
  name: [{ required: true, message: '请输入平台名称', trigger: 'blur' }],
  apiUrl: [{ required: true, message: '请输入API地址', trigger: 'blur' }],
  apiKey: [{ required: true, message: '请输入API密钥', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }]
}

// 模拟数据
const mockData: Platform[] = [
  {
    id: 1,
    name: '阿里云短信',
    apiUrl: 'https://dysmsapi.aliyuncs.com',
    apiKey: 'LTAI5tB8xZ9Z1Z1Z1Z1Z1Z1Z',
    status: 'active',
    createdAt: '2024-01-15 10:30:00'
  },
  {
    id: 2,
    name: '腾讯云短信',
    apiUrl: 'https://sms.tencentcloudapi.com',
    apiKey: 'AKIDZ1Z1Z1Z1Z1Z1Z1Z1Z1Z1Z1Z1Z1',
    status: 'active',
    createdAt: '2024-01-16 14:20:00'
  }
]

onMounted(() => {
  loadData()
})

const loadData = () => {
  // 模拟API调用
  setTimeout(() => {
    let filteredData = [...mockData]
    
    if (searchForm.name) {
      filteredData = filteredData.filter(item => 
        item.name.toLowerCase().includes(searchForm.name.toLowerCase())
      )
    }
    
    if (searchForm.status) {
      filteredData = filteredData.filter(item => item.status === searchForm.status)
    }
    
    platformList.value = filteredData
    pagination.total = filteredData.length
  }, 500)
}

const handleSearch = () => {
  pagination.current = 1
  loadData()
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.status = ''
  handleSearch()
}

const handleAdd = () => {
  dialogTitle.value = '新增平台'
  platformForm.id = 0
  platformForm.name = ''
  platformForm.apiUrl = ''
  platformForm.apiKey = ''
  platformForm.status = 'active'
  dialogVisible.value = true
}

const handleEdit = (row: Platform) => {
  dialogTitle.value = '编辑平台'
  platformForm.id = row.id
  platformForm.name = row.name
  platformForm.apiUrl = row.apiUrl
  platformForm.apiKey = row.apiKey
  platformForm.status = row.status
  dialogVisible.value = true
}

const handleToggleStatus = (row: Platform) => {
  const action = row.status === 'active' ? '禁用' : '启用'
  ElMessageBox.confirm(
    `确定要${action}平台"${row.name}"吗？`,
    '提示',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(() => {
    row.status = row.status === 'active' ? 'inactive' : 'active'
    ElMessage.success(`${action}成功`)
  })
}

const handleDelete = (row: Platform) => {
  ElMessageBox.confirm(
    `确定要删除平台"${row.name}"吗？`,
    '警告',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(() => {
    const index = platformList.value.findIndex(item => item.id === row.id)
    if (index > -1) {
      platformList.value.splice(index, 1)
      ElMessage.success('删除成功')
    }
  })
}

const handleSubmit = async () => {
  if (!platformFormRef.value) return
  
  await platformFormRef.value.validate((valid) => {
    if (valid) {
      submitLoading.value = true
      
      setTimeout(() => {
        submitLoading.value = false
        
        if (platformForm.id === 0) {
          // 新增
          const newPlatform: Platform = {
            id: Date.now(),
            name: platformForm.name,
            apiUrl: platformForm.apiUrl,
            apiKey: platformForm.apiKey,
            status: platformForm.status,
            createdAt: new Date().toLocaleString()
          }
          platformList.value.unshift(newPlatform)
          ElMessage.success('新增成功')
        } else {
          // 编辑
          const index = platformList.value.findIndex(item => item.id === platformForm.id)
          if (index > -1) {
            platformList.value[index] = {
              ...platformList.value[index],
              name: platformForm.name,
              apiUrl: platformForm.apiUrl,
              apiKey: platformForm.apiKey,
              status: platformForm.status
            }
            ElMessage.success('编辑成功')
          }
        }
        
        dialogVisible.value = false
      }, 500)
    }
  })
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
.sms-platform-container {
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