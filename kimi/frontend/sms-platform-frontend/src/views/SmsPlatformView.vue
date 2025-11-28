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
import { smsPlatformService, type SmsPlatform, type SmsPlatformForm, type SmsPlatformQuery } from '@/api/sms-platform'

const searchForm = reactive({
  name: '',
  status: ''
})

const platformList = ref<SmsPlatform[]>([])

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const dialogVisible = ref(false)
const dialogTitle = ref('新增平台')
const submitLoading = ref(false)
const platformFormRef = ref<FormInstance>()

const platformForm = reactive<SmsPlatformForm>({
  name: '',
  apiUrl: '',
  apiKey: '',
  status: 'active'
})

const platformRules: FormRules = {
  name: [{ required: true, message: '请输入平台名称', trigger: 'blur' }],
  apiUrl: [{ required: true, message: '请输入API地址', trigger: 'blur' }],
  apiKey: [{ required: true, message: '请输入API密钥', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }]
}



onMounted(() => {
  loadData()
})

const loadData = async () => {
  try {
    const query: SmsPlatformQuery = {
      current: pagination.current,
      size: pagination.pageSize,
      name: searchForm.name || undefined,
      status: searchForm.status as 'active' | 'inactive' | undefined
    }
    
    const response = await smsPlatformService.getPlatforms(query)
    if (response.code === 200) {
      platformList.value = response.data.records
      pagination.total = response.data.total
    } else {
      ElMessage.error(response.message || '获取数据失败')
    }
  } catch (error) {
    ElMessage.error('获取数据失败')
    console.error('Failed to load platforms:', error)
  }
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
  platformForm.name = ''
  platformForm.apiUrl = ''
  platformForm.apiKey = ''
  platformForm.status = 'active'
  dialogVisible.value = true
}

const handleEdit = (row: SmsPlatform) => {
  dialogTitle.value = '编辑平台'
  platformForm.id = row.id
  platformForm.name = row.name
  platformForm.apiUrl = row.apiUrl
  platformForm.apiKey = row.apiKey
  platformForm.status = row.status
  dialogVisible.value = true
}

const handleToggleStatus = async (row: SmsPlatform) => {
  const action = row.status === 'active' ? '禁用' : '启用'
  try {
    await ElMessageBox.confirm(
      `确定要${action}平台"${row.name}"吗？`,
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    const newStatus = row.status === 'active' ? 'inactive' : 'active'
    const response = await smsPlatformService.updatePlatformStatus(row.id, newStatus)
    
    if (response.code === 200) {
      row.status = newStatus
      ElMessage.success(`${action}成功`)
    } else {
      ElMessage.error(response.message || `${action}失败`)
    }
  } catch (error) {
    // 用户取消操作
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
      console.error('Failed to toggle status:', error)
    }
  }
}

const handleDelete = async (row: SmsPlatform) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除平台"${row.name}"吗？`,
      '警告',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    const response = await smsPlatformService.deletePlatform(row.id)
    
    if (response.code === 200) {
      const index = platformList.value.findIndex(item => item.id === row.id)
      if (index > -1) {
        platformList.value.splice(index, 1)
        ElMessage.success('删除成功')
      }
    } else {
      ElMessage.error(response.message || '删除失败')
    }
  } catch (error) {
    // 用户取消操作
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
      console.error('Failed to delete platform:', error)
    }
  }
}

const handleSubmit = async () => {
  if (!platformFormRef.value) return
  
  await platformFormRef.value.validate(async (valid) => {
    if (valid) {
      submitLoading.value = true
      
      try {
        let response
        if (platformForm.id) {
          // 编辑
          response = await smsPlatformService.updatePlatform(platformForm.id, platformForm)
        } else {
          // 新增
          response = await smsPlatformService.createPlatform(platformForm)
        }
        
        if (response.code === 200) {
          ElMessage.success(platformForm.id ? '编辑成功' : '新增成功')
          dialogVisible.value = false
          loadData() // 重新加载数据
        } else {
          ElMessage.error(response.message || '操作失败')
        }
      } catch (error) {
        ElMessage.error('操作失败')
        console.error('Failed to submit form:', error)
      } finally {
        submitLoading.value = false
      }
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