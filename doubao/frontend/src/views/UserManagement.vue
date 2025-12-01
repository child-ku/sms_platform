<template>
  <div class="user-management">
    <h2>用户管理</h2>
    <!-- 搜索区域 -->
    <div class="search-container" style="margin: 20px 0;">
      <el-form :model="searchForm" inline>
        <el-form-item label="用户名">
          <el-input v-model="searchForm.username" placeholder="请输入用户名" style="width: 200px;"></el-input>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" style="width: 120px;">
            <el-option label="全部" value=""></el-option>
            <el-option label="活跃" value="active"></el-option>
            <el-option label="禁用" value="disabled"></el-option>
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">查询</el-button>
        </el-form-item>
        <el-form-item>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </div>
    <el-button type="primary" @click="openAddUserDialog">添加用户</el-button>
    <el-table :data="users" border style="width: 100%; margin-top: 20px;">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="username" label="用户名" />
      <el-table-column prop="email" label="邮箱" />
      <el-table-column prop="phone" label="手机号" />
      <el-table-column prop="roleName" label="角色" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="scope">
          <el-tag :type="scope.row.status === 'active' ? 'success' : 'danger'">
            {{ scope.row.status === 'active' ? '活跃' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="createTime" label="创建时间" width="180" />
      <el-table-column prop="updateTime" label="更新时间" width="180" />
      <el-table-column label="操作" width="250">
        <template #default="scope">
          <el-button type="primary" size="small" @click="openEditUserDialog(scope.row)">编辑</el-button>
          <el-button type="danger" size="small" @click="deleteUser(scope.row.id)">删除</el-button>
          <el-button type="info" size="small" @click="assignRoles(scope.row)">分配角色</el-button>
          <el-button
            :type="scope.row.status === 'active' ? 'warning' : 'success'"
            size="small"
            @click="toggleUserStatus(scope.row)"
          >
            {{ scope.row.status === 'active' ? '禁用' : '启用' }}
          </el-button>
        </template>
      </el-table-column>
    </el-table>
    <!-- 分页组件 -->
    <div class="pagination-container" style="margin-top: 20px; display: flex; justify-content: flex-end;">
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.pageSize"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        :total="pagination.total"
        @size-change="handlePageSizeChange"
        @current-change="handlePageChange"
      />
    </div>
    <!-- 添加/编辑用户对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="500px">
      <el-form :model="userForm" :rules="userRules" ref="userFormRef" label-width="100px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="userForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="userForm.email" placeholder="请输入邮箱" type="email" />
        </el-form-item>
        <el-form-item label="手机号" prop="phone">
          <el-input v-model="userForm.phone" placeholder="请输入手机号" />
        </el-form-item>
        <el-form-item label="密码" v-if="!userForm.id" prop="password">
          <el-input v-model="userForm.password" placeholder="请输入密码" type="password" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="userForm.status" placeholder="请选择状态">
            <el-option label="活跃" value="active" />
            <el-option label="禁用" value="disabled" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveUser">确定</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 分配角色对话框 -->
    <el-dialog title="分配角色" :visible.sync="roleAssignDialogVisible" width="500px">
      <el-table
        :data="roles"
        border
        style="width: 100%; margin-bottom: 20px;"
        ref="roleTable"
        :default-selection="getDefaultSelection"
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="角色名称" />
        <el-table-column prop="description" label="角色描述" />
      </el-table>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="roleAssignDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveRoleAssignment">确定</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, watch } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, Table } from 'element-plus'
import { userApi, type User, type UserRequest } from '../utils/api'

// 用户列表数据
const users = ref<User[]>([])

// 角色列表数据
const roles = ref([
  { id: 1, name: '超级管理员', description: '拥有系统所有权限' },
  { id: 2, name: '普通管理员', description: '拥有部分系统权限' },
  { id: 3, name: '普通用户', description: '拥有基础功能权限' }
])

// 分页相关
const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 查询条件
const searchForm = reactive({
  username: '',
  status: ''
})

// 对话框状态
const dialogVisible = ref(false)
const roleAssignDialogVisible = ref(false)
const dialogTitle = ref('添加用户')

// Watch dialogVisible changes
watch(dialogVisible, (newValue) => {
  console.log('dialogVisible changed to:', newValue);
});

// 用户表单
const userForm = reactive({
  id: 0,
  username: '',
  email: '',
  phone: '',
  password: '',
  status: 'active'
})

// 分配角色相关
const selectedRoleIds = ref<number[]>([])
const roleTable = ref<Table>()
const currentUser = ref<{id: number}>({ id: 0 })

// 表单相关
const userFormRef = ref<FormInstance>()
const userRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 2, max: 20, message: '用户名长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入有效的邮箱地址', trigger: 'blur' }
  ],
  phone: [
    { required: true, message: '请输入手机号', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入有效的手机号', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度在 6 到 20 个字符', trigger: 'blur' }
  ],
  status: [
    { required: true, message: '请选择状态', trigger: 'change' }
  ]
}

// 获取默认选中的角色
const getDefaultSelection = () => {
  return roles.value.filter(role => selectedRoleIds.value.includes(role.id))
}

// 页面加载时获取用户列表
onMounted(() => {
  fetchUsers()
})

// 获取用户列表
const fetchUsers = async () => {
  try {
    const response = await userApi.getUsers(
      pagination.page,
      pagination.pageSize,
      searchForm.username,
      searchForm.status
    )
    users.value = response.items
    pagination.total = response.total
  } catch (error) {
    ElMessage.error('获取用户列表失败')
    console.error('Failed to fetch users:', error)
  }
}

// 处理分页变化
const handlePageChange = (newPage: number) => {
  pagination.page = newPage
  fetchUsers()
}

// 处理每页条数变化
const handlePageSizeChange = (newPageSize: number) => {
  pagination.pageSize = newPageSize
  pagination.page = 1
  fetchUsers()
}

// 处理查询
const handleSearch = () => {
  pagination.page = 1
  fetchUsers()
}

// 处理重置
const handleReset = () => {
  searchForm.username = ''
  searchForm.status = ''
  pagination.page = 1
  fetchUsers()
}

// 打开添加用户对话框
const openAddUserDialog = () => {
  dialogTitle.value = '添加用户'
  userForm.id = 0
  userForm.username = ''
  userForm.email = ''
  userForm.phone = ''
  userForm.password = ''
  userForm.status = 'active'
  dialogVisible.value = true
}

// 打开编辑用户对话框
const openEditUserDialog = async (user: User) => {
  dialogTitle.value = '编辑用户'
  try {
    const userDetail = await userApi.getUser(user.id)
    userForm.id = userDetail.id
    userForm.username = userDetail.username
    userForm.email = userDetail.email
    userForm.phone = userDetail.phone
    userForm.status = userDetail.status
    dialogVisible.value = true
  } catch (error) {
    ElMessage.error('获取用户详情失败')
    console.error('Failed to get user detail:', error)
  }
}

// 保存用户
const saveUser = async () => {
  if (!userFormRef.value) return
  
  await userFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        if (userForm.id === 0) {
          // 添加用户
          const userData: UserRequest = {
            username: userForm.username,
            email: userForm.email,
            phone: userForm.phone,
            password: userForm.password,
            status: userForm.status
          }
          await userApi.createUser(userData)
          ElMessage.success('用户添加成功')
        } else {
          // 编辑用户
          const userData: Partial<UserRequest> = {
            username: userForm.username,
            email: userForm.email,
            phone: userForm.phone,
            status: userForm.status
          }
          // 如果填写了密码才更新
          if (userForm.password) {
            userData.password = userForm.password
          }
          await userApi.updateUser(userForm.id, userData)
          ElMessage.success('用户编辑成功')
        }
        dialogVisible.value = false
        fetchUsers() // 重新获取用户列表
      } catch (error) {
        ElMessage.error(userForm.id === 0 ? '添加用户失败' : '编辑用户失败')
        console.error('Failed to save user:', error)
      }
    } else {
      ElMessage.error('表单验证失败')
    }
  })
}

// 删除用户
const deleteUser = (id: number) => {
  ElMessageBox.confirm(
    '此操作将永久删除该用户, 是否继续?',
    '提示',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(async () => {
    try {
      await userApi.deleteUser(id)
      ElMessage.success('用户删除成功')
      fetchUsers() // 重新获取用户列表
    } catch (error) {
      ElMessage.error('删除用户失败')
      console.error('Failed to delete user:', error)
    }
  }).catch(() => {
    ElMessage.info('已取消删除')
  })
}

// 打开分配角色对话框
const assignRoles = (user: any) => {
  currentUser.value = user
  // 模拟获取用户已分配的角色ID
  selectedRoleIds.value = [1] // 这里应该根据实际用户角色设置
  roleAssignDialogVisible.value = true
}

// 保存角色分配
const saveRoleAssignment = async () => {
  try {
    await userApi.assignRoles(currentUser.value.id, selectedRoleIds.value)
    ElMessage.success('角色分配成功')
    roleAssignDialogVisible.value = false
    fetchUsers() // 重新获取用户列表
  } catch (error) {
    ElMessage.error('分配角色失败')
    console.error('Failed to assign roles:', error)
  }
}

// 切换用户状态
const toggleUserStatus = async (user: User) => {
  const newStatus = user.status === 'active' ? 'disabled' : 'active'
  try {
    await userApi.toggleUserStatus(user.id, newStatus)
    ElMessage.success(`用户已${newStatus === 'active' ? '启用' : '禁用'}`)
    fetchUsers() // 重新获取用户列表
  } catch (error) {
    ElMessage.error(`更新用户状态失败`)
    console.error('Failed to toggle user status:', error)
  }
}
</script>

<style scoped>
.user-management {
  padding: 20px;
}
</style>