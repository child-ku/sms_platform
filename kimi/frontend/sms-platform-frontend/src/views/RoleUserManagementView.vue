<template>
  <div class="role-user-management">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>角色用户关系管理</span>
        </div>
      </template>

      <el-row :gutter="20">
        <!-- 角色列表 -->
        <el-col :span="8">
          <div class="role-list-container">
            <h4>角色列表</h4>
            <el-table
              :data="roleList"
              highlight-current-row
              @current-change="handleRoleSelect"
              style="width: 100%"
            >
              <el-table-column prop="name" label="角色名称" />
              <el-table-column prop="code" label="角色编码" width="100" />
            </el-table>
          </div>
        </el-col>

        <!-- 用户列表 -->
        <el-col :span="16">
          <div class="user-list-container">
            <div class="user-list-header">
              <h4>
                用户列表 
                <el-tag v-if="selectedRole" type="info" style="margin-left: 10px">
                  当前角色: {{ selectedRole.name }}
                </el-tag>
              </h4>
              <div class="header-actions">
                <el-input
                  v-model="searchKeyword"
                  placeholder="搜索用户"
                  style="width: 200px; margin-right: 10px"
                  clearable
                  @clear="handleSearch"
                  @keyup.enter="handleSearch"
                />
                <el-button type="primary" @click="handleSearch">
                  <el-icon><Search /></el-icon>
                  搜索
                </el-button>
                <el-button 
                  type="success" 
                  :disabled="!selectedRole"
                  @click="handleAddUsers"
                >
                  <el-icon><Plus /></el-icon>
                  添加用户
                </el-button>
              </div>
            </div>

            <!-- 当前角色下的用户 -->
            <el-table
              :data="userList"
              style="width: 100%"
              v-loading="loading"
            >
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
              <el-table-column label="操作" width="100" fixed="right">
                <template #default="{ row }">
                  <el-button type="danger" size="small" @click="handleRemoveUser(row)">
                    <el-icon><Delete /></el-icon>
                    移除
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
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- 添加用户对话框 -->
    <el-dialog
      v-model="addUserDialogVisible"
      title="添加用户到角色"
      width="800px"
      @close="handleAddDialogClose"
    >
      <div class="add-user-container">
        <div class="available-users">
          <h4>可选用户</h4>
          <el-table
            :data="availableUsers"
            style="width: 100%"
            max-height="400"
            @selection-change="handleSelectionChange"
          >
            <el-table-column type="selection" width="55" />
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
          </el-table>
        </div>
      </div>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="addUserDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleConfirmAddUsers">确定添加</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

interface Role {
  id: number
  name: string
  code: string
  description: string
}

interface User {
  id: number
  username: string
  realName: string
  email: string
  phone: string
  status: number
  createTime: string
}

// 角色列表
const roleList = ref<Role[]>([])
const selectedRole = ref<Role | null>(null)

// 用户列表
const userList = ref<User[]>([])
const searchKeyword = ref('')

// 分页配置
const pagination = reactive({
  current: 1,
  pageSize: 10,
  total: 0
})

// 加载状态
const loading = ref(false)

// 添加用户对话框
const addUserDialogVisible = ref(false)
const availableUsers = ref<User[]>([])
const selectedUsers = ref<User[]>([])

// 模拟角色数据
const mockRoles: Role[] = [
  {
    id: 1,
    name: '超级管理员',
    code: 'SUPER_ADMIN',
    description: '系统超级管理员，拥有所有权限'
  },
  {
    id: 2,
    name: '普通管理员',
    code: 'ADMIN',
    description: '系统管理员，拥有基本管理权限'
  },
  {
    id: 3,
    name: '普通用户',
    code: 'USER',
    description: '普通用户，拥有基本操作权限'
  }
]

// 模拟用户数据
const mockUsers: User[] = [
  {
    id: 1,
    username: 'admin',
    realName: '系统管理员',
    email: 'admin@example.com',
    phone: '13800138000',
    status: 1,
    createTime: '2024-01-01 10:00:00'
  },
  {
    id: 2,
    username: 'zhangsan',
    realName: '张三',
    email: 'zhangsan@example.com',
    phone: '13800138001',
    status: 1,
    createTime: '2024-01-02 10:00:00'
  },
  {
    id: 3,
    username: 'lisi',
    realName: '李四',
    email: 'lisi@example.com',
    phone: '13800138002',
    status: 1,
    createTime: '2024-01-03 10:00:00'
  },
  {
    id: 4,
    username: 'wangwu',
    realName: '王五',
    email: 'wangwu@example.com',
    phone: '13800138003',
    status: 0,
    createTime: '2024-01-04 10:00:00'
  },
  {
    id: 5,
    username: 'zhaoliu',
    realName: '赵六',
    email: 'zhaoliu@example.com',
    phone: '13800138004',
    status: 1,
    createTime: '2024-01-05 10:00:00'
  }
]

// 角色用户关系映射（模拟数据）
const roleUserRelations = ref<Record<number, number[]>>({
  1: [1, 2, 3, 4, 5], // 超级管理员拥有所有用户
  2: [2, 3], // 普通管理员拥有部分用户
  3: [4, 5] // 普通用户拥有部分用户
})

// 获取角色列表
const fetchRoles = () => {
  // 模拟API调用
  setTimeout(() => {
    roleList.value = mockRoles
  }, 500)
}

// 获取用户列表
const fetchUsers = () => {
  if (!selectedRole.value) return
  
  loading.value = true
  
  // 模拟API调用
  setTimeout(() => {
    const userIds = roleUserRelations.value[selectedRole.value!.id] || []
    let filteredUsers = mockUsers.filter(user => userIds.includes(user.id))
    
    // 搜索过滤
    if (searchKeyword.value) {
      const keyword = searchKeyword.value.toLowerCase()
      filteredUsers = filteredUsers.filter(user => 
        user.username.toLowerCase().includes(keyword) ||
        user.realName.toLowerCase().includes(keyword) ||
        user.email.toLowerCase().includes(keyword)
      )
    }
    
    userList.value = filteredUsers
    pagination.total = filteredUsers.length
    loading.value = false
  }, 500)
}

// 搜索
const handleSearch = () => {
  pagination.current = 1
  fetchUsers()
}

// 选择角色
const handleRoleSelect = (role: Role) => {
  selectedRole.value = role
  searchKeyword.value = ''
  fetchUsers()
}

// 添加用户
const handleAddUsers = () => {
  if (!selectedRole.value) return
  
  // 获取当前角色已有的用户ID
  const currentUserIds = roleUserRelations.value[selectedRole.value.id] || []
  
  // 过滤出可选用户（不在当前角色中的用户）
  availableUsers.value = mockUsers.filter(user => !currentUserIds.includes(user.id))
  
  addUserDialogVisible.value = true
}

// 移除用户
const handleRemoveUser = (user: User) => {
  if (!selectedRole.value) return
  
  ElMessageBox.confirm(
    `确定要将用户 "${user.realName}" 从角色 "${selectedRole.value.name}" 中移除吗？`,
    '提示',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(() => {
    // 模拟API调用
    const userIds = roleUserRelations.value[selectedRole.value!.id] || []
    const index = userIds.indexOf(user.id)
    if (index > -1) {
      userIds.splice(index, 1)
    }
    
    ElMessage.success('移除成功')
    fetchUsers()
  }).catch(() => {})
}

// 选择用户变化
const handleSelectionChange = (selection: User[]) => {
  selectedUsers.value = selection
}

// 确认添加用户
const handleConfirmAddUsers = () => {
  if (!selectedRole.value || selectedUsers.value.length === 0) {
    ElMessage.warning('请选择要添加的用户')
    return
  }
  
  // 模拟API调用
  const userIds = roleUserRelations.value[selectedRole.value.id] || []
  selectedUsers.value.forEach(user => {
    if (!userIds.includes(user.id)) {
      userIds.push(user.id)
    }
  })
  
  addUserDialogVisible.value = false
  ElMessage.success(`成功添加 ${selectedUsers.value.length} 个用户`)
  fetchUsers()
}

// 关闭添加对话框
const handleAddDialogClose = () => {
  selectedUsers.value = []
}

// 分页变化
const handleSizeChange = (val: number) => {
  pagination.pageSize = val
  fetchUsers()
}

const handleCurrentChange = (val: number) => {
  pagination.current = val
  fetchUsers()
}

onMounted(() => {
  fetchRoles()
})
</script>

<style scoped>
.role-user-management {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.role-list-container {
  background-color: #f5f5f5;
  padding: 20px;
  border-radius: 4px;
  min-height: 600px;
}

.role-list-container h4 {
  margin-top: 0;
  margin-bottom: 15px;
  color: #333;
}

.user-list-container {
  padding-left: 20px;
}

.user-list-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.user-list-header h4 {
  margin: 0;
  color: #333;
}

.header-actions {
  display: flex;
  align-items: center;
}

.add-user-container {
  padding: 20px;
}

.available-users h4 {
  margin-top: 0;
  margin-bottom: 15px;
  color: #333;
}

.el-pagination {
  margin-top: 20px;
  text-align: right;
}
</style>