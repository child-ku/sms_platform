<template>
  <div class="sms-template-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>短信模板管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增模板
          </el-button>
        </div>
      </template>
      
      <!-- 搜索栏 -->
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="模板名称">
          <el-input v-model="searchForm.name" placeholder="请输入模板名称" />
        </el-form-item>
        <el-form-item label="模板类型">
          <el-select v-model="searchForm.type" placeholder="请选择模板类型">
            <el-option label="全部" value="" />
            <el-option label="验证码" value="verification" />
            <el-option label="通知" value="notification" />
            <el-option label="营销" value="marketing" />
          </el-select>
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
      <el-table :data="templateList" border style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="模板名称" />
        <el-table-column prop="type" label="模板类型" width="100">
          <template #default="{ row }">
            <el-tag :type="getTypeTag(row.type)">
              {{ getTypeLabel(row.type) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="content" label="模板内容" show-overflow-tooltip />
        <el-table-column prop="platform" label="所属平台" width="120" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'active' ? 'success' : 'danger'">
              {{ row.status === 'active' ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createdAt" label="创建时间" width="160" />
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
      width="600px"
    >
      <el-form
        ref="templateFormRef"
        :model="templateForm"
        :rules="templateRules"
        label-width="100px"
      >
        <el-form-item label="模板名称" prop="name">
          <el-input v-model="templateForm.name" placeholder="请输入模板名称" />
        </el-form-item>
        <el-form-item label="模板类型" prop="type">
          <el-select v-model="templateForm.type" placeholder="请选择模板类型">
            <el-option label="验证码" value="verification" />
            <el-option label="通知" value="notification" />
            <el-option label="营销" value="marketing" />
          </el-select>
        </el-form-item>
        <el-form-item label="所属平台" prop="platform">
          <el-select v-model="templateForm.platform" placeholder="请选择所属平台">
            <el-option label="阿里云短信" value="阿里云短信" />
            <el-option label="腾讯云短信" value="腾讯云短信" />
          </el-select>
        </el-form-item>
        <el-form-item label="模板内容" prop="content">
          <el-input
            v-model="templateForm.content"
            type="textarea"
            :rows="4"
            placeholder="请输入模板内容，变量使用{变量名}格式"
          />
        </el-form-item>
        <el-form-item label="变量说明">
          <el-tag
            v-for="variable in getVariables()"
            :key="variable"
            style="margin-right: 8px; margin-bottom: 8px;"
          >
            {{ variable }}
          </el-tag>
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-radio-group v-model="templateForm.status">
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
import { smsTemplateService, type SmsTemplate, type SmsTemplateForm, type SmsTemplateQuery } from '@/api/sms-template'

const searchForm = reactive({
  name: '',
  type: '',
  status: ''
})

const templateList = ref<SmsTemplate[]>([])

const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

const dialogVisible = ref(false)
const dialogTitle = ref('新增模板')
const submitLoading = ref(false)
const templateFormRef = ref<FormInstance>()

const templateForm = reactive<SmsTemplateForm>({
  name: '',
  type: 'verification',
  content: '',
  platform: '',
  status: 'active'
})

const templateRules: FormRules = {
  name: [{ required: true, message: '请输入模板名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择模板类型', trigger: 'change' }],
  platform: [{ required: true, message: '请选择所属平台', trigger: 'change' }],
  content: [{ required: true, message: '请输入模板内容', trigger: 'blur' }],
  status: [{ required: true, message: '请选择状态', trigger: 'change' }]
}



const getTypeLabel = (type: string) => {
  const typeMap = {
    verification: '验证码',
    notification: '通知',
    marketing: '营销'
  }
  return typeMap[type as keyof typeof typeMap] || type
}

const getTypeTag = (type: string) => {
  const tagMap = {
    verification: 'primary',
    notification: 'success',
    marketing: 'warning'
  }
  return tagMap[type as keyof typeof tagMap] || 'info'
}

const getVariables = () => {
  const matches = templateForm.content.match(/\{([^}]+)\}/g)
  return matches ? matches.map(v => v.slice(1, -1)) : []
}

onMounted(() => {
  loadData()
})

const loadData = async () => {
  try {
    const query: SmsTemplateQuery = {
      current: pagination.current,
      size: pagination.pageSize,
      name: searchForm.name || undefined,
      type: searchForm.type as 'verification' | 'notification' | 'marketing' | undefined,
      status: searchForm.status as 'active' | 'inactive' | undefined
    }
    
    const response = await smsTemplateService.getTemplates(query)
    if (response.code === 200) {
      templateList.value = response.data.records
      pagination.total = response.data.total
    } else {
      ElMessage.error(response.message || '获取数据失败')
    }
  } catch (error) {
    ElMessage.error('获取数据失败')
    console.error('Failed to load templates:', error)
  }
}

const handleSearch = () => {
  pagination.current = 1
  loadData()
}

const handleReset = () => {
  searchForm.name = ''
  searchForm.type = ''
  searchForm.status = ''
  handleSearch()
}

const handleAdd = () => {
  dialogTitle.value = '新增模板'
  templateForm.name = ''
  templateForm.type = 'verification'
  templateForm.content = ''
  templateForm.platform = ''
  templateForm.status = 'active'
  dialogVisible.value = true
}

const handleEdit = (row: SmsTemplate) => {
  dialogTitle.value = '编辑模板'
  templateForm.id = row.id
  templateForm.name = row.name
  templateForm.type = row.type
  templateForm.content = row.content
  templateForm.platform = row.platform
  templateForm.status = row.status
  dialogVisible.value = true
}

const handleToggleStatus = async (row: SmsTemplate) => {
  const action = row.status === 'active' ? '禁用' : '启用'
  try {
    await ElMessageBox.confirm(
      `确定要${action}模板"${row.name}"吗？`,
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    const newStatus = row.status === 'active' ? 'inactive' : 'active'
    const response = await smsTemplateService.updateTemplateStatus(row.id, newStatus)
    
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

const handleDelete = async (row: SmsTemplate) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除模板"${row.name}"吗？`,
      '警告',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    const response = await smsTemplateService.deleteTemplate(row.id)
    
    if (response.code === 200) {
      const index = templateList.value.findIndex(item => item.id === row.id)
      if (index > -1) {
        templateList.value.splice(index, 1)
        ElMessage.success('删除成功')
      }
    } else {
      ElMessage.error(response.message || '删除失败')
    }
  } catch (error) {
    // 用户取消操作
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
      console.error('Failed to delete template:', error)
    }
  }
}

const handleSubmit = async () => {
  if (!templateFormRef.value) return
  
  await templateFormRef.value.validate(async (valid) => {
    if (valid) {
      submitLoading.value = true
      
      try {
        let response
        if (templateForm.id) {
          // 编辑
          response = await smsTemplateService.updateTemplate(templateForm.id, templateForm)
        } else {
          // 新增
          response = await smsTemplateService.createTemplate(templateForm)
        }
        
        if (response.code === 200) {
          ElMessage.success(templateForm.id ? '编辑成功' : '新增成功')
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
.sms-template-container {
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