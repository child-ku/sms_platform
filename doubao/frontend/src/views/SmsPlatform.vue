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
            <template #default>
            <el-button type="text" @click="handleEdit">编辑</el-button>
            <el-button type="text" @click="handleDelete">删除</el-button>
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
import { ElCard, ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElButton, ElTable, ElTableColumn, ElTag, ElPagination, ElMessage, ElDialog } from 'element-plus'
import type { FormInstance } from 'element-plus'
import { smsPlatformApi } from '../utils/api'

// 开发调试
console.log('API模块已导入');

// 平台列表数据
const platformList = ref<any[]>([])

const searchForm = reactive({
  name: '',
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 加载中状态
const loading = ref(false)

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
// 获取平台列表
const fetchPlatformList = async () => {
  loading.value = true
  console.log('开始获取平台列表...', {
    page: pagination.page,
    pageSize: pagination.pageSize,
    name: searchForm.name,
    status: searchForm.status
  })
  
  try {
    console.log('调用API获取平台列表')
    const response = await smsPlatformApi.getPlatforms(
      pagination.page, 
      pagination.pageSize,
      searchForm.name,
      searchForm.status
    )
    
    console.log('API响应数据:', response)
    
    if (response && response.items) {
      // 调整字段名称以匹配前端组件
      platformList.value = response.items.map((item: any) => ({
        id: item.id,
        name: item.name,
        apiUrl: item.api_url,
        apiKey: item.api_key,
        status: item.status,
        createTime: item.create_time,
        updateTime: item.update_time || ''
      }))
      
      // 更新分页信息
      pagination.total = response.total || 0
      // 移除不存在的totalPages属性
      
      console.log('数据加载成功，共', platformList.value.length, '条记录')
    } else {
      console.error('API响应格式错误:', response)
      ElMessage.error('获取平台列表失败：响应格式错误')
    }
  } catch (error) {
    ElMessage.error('获取平台列表失败')
    console.error('Error fetching platforms:', error)
    if (error instanceof Error) {
      console.error('Error message:', error.message)
    }
  } finally {
    loading.value = false
  }
}

// 打开添加平台对话框
const handleAdd = () => {
  dialogTitle.value = '添加平台'
  // 重置表单
  platformForm.id = 0
  platformForm.name = ''
  platformForm.apiUrl = ''
  platformForm.apiKey = ''
  platformForm.status = '1'
  // 清除表单验证
  platformFormRef.value?.clearValidate()
  dialogVisible.value = true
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
  platformFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      const platformData = {
        name: platformForm.name,
        api_url: platformForm.apiUrl,
        api_key: platformForm.apiKey,
        status: parseInt(platformForm.status)
      }
      
      try {
        if (platformForm.id === 0) {
          // 添加平台
          // 将status转换为string类型以匹配接口要求
          await smsPlatformApi.createPlatform({...platformData, status: platformData.status.toString()})
          ElMessage.success('添加平台成功')
        } else {
          // 编辑平台
          // 将status转换为string类型以匹配接口要求
          await smsPlatformApi.updatePlatform(platformForm.id, {...platformData, status: platformData.status.toString()})
          ElMessage.success('编辑平台成功')
        }
        
        dialogVisible.value = false
        // 重新加载列表
        fetchPlatformList()
      } catch (error) {
        ElMessage.error(platformForm.id === 0 ? '添加平台失败' : '编辑平台失败')
        console.error('Error saving platform:', error)
      }
    }
  })
}

// 删除平台
const handleDelete = async (row: any) => {
  try {
    await smsPlatformApi.deletePlatform(row.id)
    ElMessage.success('删除平台成功')
    // 重新加载列表
    fetchPlatformList()
  } catch (error) {
    ElMessage.error('删除平台失败')
    console.error('Error deleting platform:', error)
  }
}

// 搜索平台
const handleSearch = () => {
  pagination.page = 1
  fetchPlatformList()
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.status = ''
}

// 处理页码大小变化
const handleSizeChange = (val: number) => {
  pagination.pageSize = val
  pagination.page = 1
  fetchPlatformList()
}

// 处理页码变化
const handleCurrentChange = (val: number) => {
  pagination.page = val
  fetchPlatformList()
}

// 页面加载时获取数据
onMounted(() => {
  console.log('页面已加载，开始获取数据...')
  fetchPlatformList()
})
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