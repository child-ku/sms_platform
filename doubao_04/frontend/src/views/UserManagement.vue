<template>
  <div class="user-management">
    <h2>用户管理</h2>
    
    <!-- 搜索和添加用户区域 -->
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
      <div style="display: flex; gap: 10px;">
        <el-input v-model="searchParams.username" placeholder="用户名" style="width: 150px;" />
        <el-input v-model="searchParams.email" placeholder="邮箱" style="width: 200px;" />
        <el-input v-model="searchParams.phone" placeholder="手机号" style="width: 150px;" />
        <el-select v-model="searchParams.status" placeholder="状态" style="width: 100px;">
          <el-option label="活跃" value="1" />
          <el-option label="禁用" value="0" />
        </el-select>
        <el-select v-model="searchParams.role_id" placeholder="角色" style="width: 150px;">
          <el-option label="全部" value="" />
          <el-option v-for="role in roles" :key="role.id" :label="role.name" :value="role.id" />
        </el-select>
        <el-button type="primary" @click="getUsers">搜索</el-button>
      </div>
      <el-button type="primary" @click="openAddUserDialog">添加用户</el-button>
    </div>
    
    <!-- 用户列表 -->
    <el-table :data="users" border style="width: 100%; margin-bottom: 20px;">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="username" label="用户名" />
      <el-table-column prop="email" label="邮箱" />
      <el-table-column prop="phone" label="手机号" />
      <el-table-column prop="role.name" label="角色" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="scope">
          <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
            {{ scope.row.status === 1 ? '活跃' : '禁用' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="create_time" label="创建时间" width="180" />
      <el-table-column prop="update_time" label="更新时间" width="180" />
      <el-table-column label="操作" width="250">
        <template #default="scope">
          <el-button type="primary" size="small" @click="openEditUserDialog(scope.row)">编辑</el-button>
          <el-button type="danger" size="small" @click="deleteUser(scope.row.id)">删除</el-button>
          <el-button type="info" size="small" @click="assignRoles(scope.row)">分配角色</el-button>
          <el-button
            :type="scope.row.status === 1 ? 'warning' : 'success'"
            size="small"
            @click="toggleUserStatus(scope.row)"
          >
            {{ scope.row.status === 1 ? '禁用' : '启用' }}
          </el-button>
        </template>
      </el-table-column>
    </el-table>
    
    <!-- 分页组件 -->
    <el-pagination
      v-model:current-page="pagination.page"
      v-model:page-size="pagination.pageSize"
      :total="pagination.total"
      :page-sizes="[10, 20, 50, 100]"
      layout="total, sizes, prev, pager, next, jumper"
      @size-change="getUsers"
      @current-change="getUsers"
    />

    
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
import { ElMessage, ElMessageBox, FormInstance, Table } from 'element-plus'
import { userApi, roleApi } from '@/utils/api'

// 用户列表数据
const users = ref([])

// 角色列表数据
const roles = ref([])

// 分页相关数据
const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

// 搜索条件
const searchParams = reactive({
  username: '',
  email: '',
  phone: '',
  status: '',
  role_id: ''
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
const currentUser = ref({})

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

// 获取用户列表
const getUsers = async () => {
  try {
    const params = {
      page: pagination.page,
      page_size: pagination.pageSize,
      ...searchParams
    }
    
    // 移除空值参数
    Object.keys(params).forEach(key => {
      if (params[key] === '') {
        delete params[key]
      }
    })
    
    const response = await userApi.getUsers(params)
    users.value = response.items
    pagination.total = response.total
  } catch (error) {
    ElMessage.error('获取用户列表失败')
    console.error('Error getting users:', error)
  }
}

// 获取角色列表
const getRoles = async () => {
  try {
    const response = await roleApi.getRoles({})
    roles.value = response
  } catch (error) {
    ElMessage.error('获取角色列表失败')
    console.error('Error getting roles:', error)
  }
}

// 页面加载时获取用户和角色列表
onMounted(async () => {
  await Promise.all([getUsers(), getRoles()])
})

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
const openEditUserDialog = (user: any) => {
  dialogTitle.value = '编辑用户'
  userForm.id = user.id
  userForm.username = user.username
  userForm.email = user.email
  userForm.phone = user.phone
  userForm.status = user.status === 1 ? 'active' : 'disabled'
  userForm.role_id = user.role.id
  dialogVisible.value = true
}

// 保存用户
const saveUser = async () => {
  try {
    userFormRef.value?.validate(async (valid) => {
      if (valid) {
        if (userForm.id === 0) {
          // 添加用户
          await userApi.createUser({
            ...userForm,
            status: userForm.status === 'active' ? 1 : 0
          })
          ElMessage.success('用户添加成功')
        } else {
          // 编辑用户
          await userApi.updateUser(userForm.id, {
            ...userForm,
            status: userForm.status === 'active' ? 1 : 0
          })
          ElMessage.success('用户编辑成功')
        }
        
        dialogVisible.value = false
        await getUsers() // 刷新用户列表
      } else {
        ElMessage.error('表单验证失败')
        return false
      }
    })
  } catch (error) {
    ElMessage.error('保存用户失败')
    console.error('Error saving user:', error)
  }
}

// 删除用户
const deleteUser = async (id: number) => {
  try {
    await ElMessageBox.confirm(
      '此操作将永久删除该用户, 是否继续?',
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    
    await userApi.deleteUser(id)
    ElMessage.success('用户删除成功')
    await getUsers() // 刷新用户列表
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除用户失败')
      console.error('Error deleting user:', error)
    } else {
      ElMessage.info('已取消删除')
    }
  }
}

// 打开分配角色对话框
const assignRoles = (user: any) => {
  currentUser.value = user
  // 模拟获取用户已分配的角色ID
  selectedRoleIds.value = [1] // 这里应该根据实际用户角色设置
  roleAssignDialogVisible.value = true
}

// 保存角色分配
const saveRoleAssignment = () => {
  // 这里应该调用API保存角色分配
  ElMessage.success('角色分配成功')
  roleAssignDialogVisible.value = false
}

// 切换用户状态
const toggleUserStatus = async (user: any) => {
  try {
    const newStatus = user.status === 'active' ? 0 : 1
    await userApi.updateUser(user.id, {
      status: newStatus
    })
    
    ElMessage.success(`用户已${newStatus === 1 ? '启用' : '禁用'}`)
    await getUsers() // 刷新用户列表
  } catch (error) {
    ElMessage.error('切换用户状态失败')
    console.error('Error toggling user status:', error)
  }
}
</script>

<style scoped>
.user-management {
  padding: 20px;
}
</style>