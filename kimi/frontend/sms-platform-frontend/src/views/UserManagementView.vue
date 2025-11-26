<template>
  <div class="user-management">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>用户管理</span>
          <div class="header-buttons">
            <el-button @click="handleImport" size="small">
              <el-icon><Upload /></el-icon>
              导入
            </el-button>
            <el-button @click="handleExport" size="small">
              <el-icon><Download /></el-icon>
              导出
            </el-button>
            <el-button type="primary" @click="handleAdd">
              <el-icon><Plus /></el-icon>
              新增用户
            </el-button>
          </div>
        </div>
      </template>

      <!-- 搜索表单 -->
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="用户名">
          <el-input v-model="searchForm.username" placeholder="请输入用户名" clearable />
        </el-form-item>
        <el-form-item label="真实姓名">
          <el-input v-model="searchForm.realName" placeholder="请输入真实姓名" clearable />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="searchForm.email" placeholder="请输入邮箱" clearable />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable>
            <el-option label="启用" :value="1" />
            <el-option label="禁用" :value="0" />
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

      <!-- 批量操作 -->
      <div class="batch-operate" v-if="selectedUsers.length > 0">
        <el-button type="danger" size="small" @click="handleBatchDelete">
          <el-icon><Delete /></el-icon>
          批量删除
        </el-button>
        <el-button type="warning" size="small" @click="handleBatchDisable">
          <el-icon><Lock /></el-icon>
          批量禁用
        </el-button>
        <el-button type="success" size="small" @click="handleBatchEnable">
          <el-icon><Unlock /></el-icon>
          批量启用
        </el-button>
        <span class="selected-count">已选择 {{ selectedUsers.length }} 项</span>
      </div>

      <!-- 数据表格 -->
      <el-table 
        :data="userList" 
        border 
        stripe 
        style="width: 100%"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" />
        <el-table-column prop="realName" label="真实姓名" />
        <el-table-column prop="email" label="邮箱" />
        <el-table-column prop="phone" label="手机号" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'">
              {{ row.status === 1 ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间" width="180" />
        <el-table-column prop="updateTime" label="更新时间" width="180" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">
              <el-icon><Edit /></el-icon>
              编辑
            </el-button>
            <el-button type="danger" size="small" @click="handleDelete(row)">
              <el-icon><Delete /></el-icon>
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
      />
    </el-card>

    <!-- 新增/编辑对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="dialogTitle"
      width="500px"
      @close="handleDialogClose"
    >
      <el-form ref="userFormRef" :model="userForm" :rules="userRules" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="userForm.username" placeholder="请输入用户名" :disabled="isEdit" />
        </el-form-item>
        <el-form-item label="真实姓名" prop="realName">
          <el-input v-model="userForm.realName" placeholder="请输入真实姓名" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="userForm.email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="手机号" prop="phone">
          <el-input v-model="userForm.phone" placeholder="请输入手机号" />
        </el-form-item>
        <el-form-item label="密码" prop="password" v-if="!isEdit">
          <el-input v-model="userForm.password" type="password" placeholder="请输入密码" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-radio-group v-model="userForm.status">
            <el-radio :label="1">启用</el-radio>
            <el-radio :label="0">禁用</el-radio>
          </el-radio-group>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">确定</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import type { User, UserForm, UserSearchParams } from '@/types/system'
import { useUserStore } from '@/stores/user'
import { Plus, Search, Refresh, Edit, Delete, Upload, Download, Lock, Unlock } from '@element-plus/icons-vue'

// 使用用户存储
const userStore = useUserStore()

// 选中的用户
const selectedUsers = ref<User[]>([])

// 搜索表单
const searchForm = reactive<UserSearchParams>({
  username: '',
  realName: '',
  email: '',
  status: undefined
})

// 用户列表
const userList = computed(() => userStore.users)

// 分页配置
const pagination = reactive({
  current: computed(() => userStore.currentPage),
  pageSize: computed(() => userStore.pageSize),
  total: computed(() => userStore.total)
})

// 对话框配置
const dialogVisible = ref(false)
const dialogTitle = ref('')
const isEdit = ref(false)

// 用户表单
const userFormRef = ref<FormInstance>()
const userForm = reactive<UserForm>({
  username: '',
  realName: '',
  email: '',
  phone: '',
  status: 1,
  password: ''
})

// 表单验证规则
const userRules: FormRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度在 3 到 20 个字符', trigger: 'blur' },
    { pattern: /^[a-zA-Z0-9_]+$/, message: '用户名只能包含字母、数字和下划线', trigger: 'blur' }
  ],
  realName: [
    { required: true, message: '请输入真实姓名', trigger: 'blur' },
    { min: 2, max: 20, message: '真实姓名长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' }
  ],
  phone: [
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度在 6 到 20 个字符', trigger: 'blur' }
  ]
}

// 模拟数据
const mockUsers: User[] = [
  {
    id: 1,
    username: 'admin',
    realName: '超级管理员',
    email: 'admin@example.com',
    phone: '13800138000',
    status: 1,
    createTime: '2024-01-01 10:00:00',
    updateTime: '2024-01-01 10:00:00'
  },
  {
    id: 2,
    username: 'user1',
    realName: '张三',
    email: 'user1@example.com',
    phone: '13900139000',
    status: 1,
    createTime: '2024-01-02 10:00:00',
    updateTime: '2024-01-02 10:00:00'
  },
  {
    id: 3,
    username: 'user2',
    realName: '李四',
    email: 'user2@example.com',
    phone: '13700137000',
    status: 0,
    createTime: '2024-01-03 10:00:00',
    updateTime: '2024-01-03 10:00:00'
  },
  {
    id: 4,
    username: 'user3',
    realName: '王五',
    email: 'user3@example.com',
    phone: '13600136000',
    status: 1,
    createTime: '2024-01-04 10:00:00',
    updateTime: '2024-01-04 10:00:00'
  },
  {
    id: 5,
    username: 'user4',
    realName: '赵六',
    email: 'user4@example.com',
    phone: '13500135000',
    status: 1,
    createTime: '2024-01-05 10:00:00',
    updateTime: '2024-01-05 10:00:00'
  }
]

// 获取用户列表
const getUserList = async () => {
  try {
    userStore.setSearchParams(searchForm)
    await userStore.fetchUsers()
  } catch (error) {
    ElMessage.error('获取用户列表失败')
  }
}

// 搜索
const handleSearch = () => {
  pagination.current = 1
  getUserList()
}

// 重置
const handleReset = () => {
  searchForm.username = ''
  searchForm.realName = ''
  searchForm.email = ''
  searchForm.status = undefined
  handleSearch()
}

// 分页大小改变
const handleSizeChange = (size: number) => {
  userStore.setPagination(pagination.current.value, size)
  getUserList()
}

// 当前页改变
const handleCurrentChange = (current: number) => {
  userStore.setPagination(current, pagination.pageSize.value)
  getUserList()
}

// 新增用户
const handleAdd = () => {
  dialogTitle.value = '新增用户'
  isEdit.value = false
  dialogVisible.value = true
  resetForm()
}

// 编辑用户
const handleEdit = (row: User) => {
  dialogTitle.value = '编辑用户'
  isEdit.value = true
  dialogVisible.value = true
  
  // 填充表单数据
  Object.assign(userForm, {
    id: row.id,
    username: row.username,
    realName: row.realName,
    email: row.email,
    phone: row.phone,
    status: row.status
  })
}

// 删除用户
const handleDelete = (row: User) => {
  ElMessageBox.confirm(`确定要删除用户 "${row.username}" 吗？`, '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    const success = await userStore.deleteUser(row.id)
    if (success) {
      getUserList()
    }
  }).catch(() => {
    // 取消删除
  })
}

// 提交表单
const handleSubmit = () => {
  userFormRef.value?.validate(async (valid) => {
    if (valid) {
      let success
      if (isEdit.value) {
        // 编辑用户
        success = await userStore.updateUser(userForm.id!, userForm)
      } else {
        // 新增用户
        success = await userStore.createUser(userForm)
      }
      
      if (success) {
        dialogVisible.value = false
        getUserList()
      }
    }
  })
}

// 表格选择变化
const handleSelectionChange = (selection: User[]) => {
  selectedUsers.value = selection
}

// 批量删除
const handleBatchDelete = () => {
  if (selectedUsers.value.length === 0) {
    ElMessage.warning('请选择要删除的用户')
    return
  }
  
  ElMessageBox.confirm(`确定要删除选中的 ${selectedUsers.value.length} 个用户吗？`, '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    const ids = selectedUsers.value.map(user => user.id)
    const success = await userStore.batchDeleteUsers(ids)
    if (success) {
      selectedUsers.value = []
      getUserList()
    }
  }).catch(() => {
    // 取消删除
  })
}

// 批量禁用
const handleBatchDisable = () => {
  if (selectedUsers.value.length === 0) {
    ElMessage.warning('请选择要禁用的用户')
    return
  }
  
  ElMessageBox.confirm(`确定要禁用选中的 ${selectedUsers.value.length} 个用户吗？`, '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    let hasError = false
    for (const user of selectedUsers.value) {
      const success = await userStore.updateUserStatus(user.id, 0)
      if (!success) {
        hasError = true
      }
    }
    
    if (!hasError) {
      selectedUsers.value = []
      getUserList()
    }
  }).catch(() => {
    // 取消操作
  })
}

// 批量启用
const handleBatchEnable = () => {
  if (selectedUsers.value.length === 0) {
    ElMessage.warning('请选择要启用的用户')
    return
  }
  
  ElMessageBox.confirm(`确定要启用选中的 ${selectedUsers.value.length} 个用户吗？`, '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    let hasError = false
    for (const user of selectedUsers.value) {
      const success = await userStore.updateUserStatus(user.id, 1)
      if (!success) {
        hasError = true
      }
    }
    
    if (!hasError) {
      selectedUsers.value = []
      getUserList()
    }
  }).catch(() => {
    // 取消操作
  })
}

// 导出用户
const handleExport = () => {
  userStore.exportUsers()
}

// 导入用户
const handleImport = () => {
  const input = document.createElement('input')
  input.type = 'file'
  input.accept = '.xlsx,.xls,.csv'
  input.onchange = async (e) => {
    const file = (e.target as HTMLInputElement).files?.[0]
    if (file) {
      const success = await userStore.importUsers(file)
      if (success) {
        getUserList()
      }
    }
  }
  input.click()
}

// 重置表单
const resetForm = () => {
  userForm.id = undefined
  userForm.username = ''
  userForm.realName = ''
  userForm.email = ''
  userForm.phone = ''
  userForm.status = 1
  userForm.password = ''
}

// 对话框关闭
const handleDialogClose = () => {
  userFormRef.value?.resetFields()
  resetForm()
}

// 页面加载时获取数据
onMounted(() => {
  getUserList()
})
</script>

<style scoped>
.user-management {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-buttons {
  display: flex;
  gap: 12px;
}

.search-form {
  margin-bottom: 20px;
}

.batch-operate {
  margin-bottom: 20px;
  padding: 12px 16px;
  background-color: #f5f7fa;
  border-radius: 4px;
  display: flex;
  align-items: center;
  gap: 12px;
}

.selected-count {
  margin-left: auto;
  color: #606266;
  font-size: 14px;
}

.el-pagination {
  margin-top: 20px;
  justify-content: flex-end;
}
</style>