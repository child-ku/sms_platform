<template>
  <div class="role-management">
    <h2>角色管理</h2>
    <el-button type="primary" @click="openAddRoleDialog">添加角色</el-button>
    <el-table :data="roles" border style="width: 100%; margin-top: 20px;">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="角色名称" />
      <el-table-column prop="description" label="角色描述" />
      <el-table-column prop="createTime" label="创建时间" width="180" />
      <el-table-column prop="updateTime" label="更新时间" width="180" />
      <el-table-column label="操作" width="200">
        <template #default="scope">
          <el-button type="primary" size="small" @click="openEditRoleDialog(scope.row)">编辑</el-button>
          <el-button type="danger" size="small" @click="deleteRole(scope.row.id)">删除</el-button>
          <el-button type="info" size="small" @click="assignMenus(scope.row)">分配菜单</el-button>
          <el-button type="info" size="small" @click="assignUsers(scope.row)">分配用户</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 添加/编辑角色对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="400px">
      <el-form :model="roleForm" :rules="roleRules" ref="roleFormRef" label-width="100px">
        <el-form-item label="角色名称" prop="name">
          <el-input v-model="roleForm.name" placeholder="请输入角色名称" />
        </el-form-item>
        <el-form-item label="角色描述" prop="description">
          <el-input v-model="roleForm.description" placeholder="请输入角色描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveRole">确定</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 分配菜单对话框 -->
    <el-dialog title="分配菜单" :visible.sync="menuAssignDialogVisible" width="500px">
      <el-tree
        ref="menuTree"
        :data="menus"
        show-checkbox
        node-key="id"
        default-expand-all
        :default-checked-keys="assignedMenuIds"
        :props="{ label: 'name', children: 'children' }"
      />
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="menuAssignDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveMenuAssignment">确定</el-button>
        </span>
      </template>
    </el-dialog>

    <!-- 分配用户对话框 -->
    <el-dialog title="分配用户" :visible.sync="userAssignDialogVisible" width="500px">
      <el-table
        :data="users"
        border
        style="width: 100%; margin-bottom: 20px;"
        ref="userTable"
        :default-selection="getDefaultSelection"
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" />
        <el-table-column prop="email" label="邮箱" />
      </el-table>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="userAssignDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveUserAssignment">确定</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance, Table } from 'element-plus'
import { ElTree } from 'element-plus'

// 角色列表数据
const roles = ref([
  {
    id: 1,
    name: '超级管理员',
    description: '拥有系统所有权限',
    createTime: '2023-01-01 10:00:00',
    updateTime: '2023-01-01 10:00:00'
  },
  {
    id: 2,
    name: '普通管理员',
    description: '拥有部分系统权限',
    createTime: '2023-01-01 11:00:00',
    updateTime: '2023-01-01 11:00:00'
  }
])

// 菜单列表数据（模拟）
const menus = ref([
  {
    id: 1,
    name: '首页',
    path: '/dashboard',
    icon: 'House',
    children: []
  },
  {
    id: 2,
    name: '短信管理',
    path: '/sms',
    icon: 'Message',
    children: [
      { id: 3, name: '短信平台维护', path: '/dashboard/sms-platform', icon: 'Setting' },
      { id: 4, name: '短信模板维护', path: '/dashboard/sms-template', icon: 'Document' },
      { id: 9, name: '短信应用管理', path: '/dashboard/sms-application', icon: 'Apps' }
    ]
  },
  {
      id: 5,
      name: '系统管理',
      path: '/system',
      icon: 'Setting',
      children: [
        { id: 6, name: '角色管理', path: '/dashboard/role-management', icon: 'User' },
        { id: 7, name: '菜单管理', path: '/dashboard/menu-management', icon: 'Menu' },
        { id: 9, name: '用户管理', path: '/dashboard/user-management', icon: 'User' }
      ]
    },
  {
    id: 8,
    name: '操作日志',
    path: '/dashboard/operation-log',
    icon: 'Clock',
    children: []
  }
])

// 用户列表数据（模拟）
const users = ref([
  { id: 1, username: 'admin', email: 'admin@example.com' },
  { id: 2, username: 'user1', email: 'user1@example.com' },
  { id: 3, username: 'user2', email: 'user2@example.com' }
])

// 对话框状态
const dialogVisible = ref(false)
const menuAssignDialogVisible = ref(false)
const userAssignDialogVisible = ref(false)
const dialogTitle = ref('添加角色')

// 角色表单
const roleForm = reactive({
  id: 0,
  name: '',
  description: ''
})

// 分配菜单相关
// 定义正确的树组件类型引用
const menuTree = ref()
const assignedMenuIds = ref<number[]>([])
const currentRole = ref({})

// 表单相关
const roleFormRef = ref<FormInstance>()
const roleRules = {
  name: [
    { required: true, message: '请输入角色名称', trigger: 'blur' },
    { min: 2, max: 20, message: '角色名称长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  description: [
    { max: 100, message: '角色描述不能超过100个字符', trigger: 'blur' }
  ]
}

// 分配用户相关
const selectedUserIds = ref<number[]>([])
const userTable = ref<Table>()

// 获取默认选中的用户
const getDefaultSelection = () => {
  return users.value.filter(user => selectedUserIds.value.includes(user.id))
}

// 页面加载时获取角色列表
onMounted(() => {
  // 实际项目中这里应该调用API获取数据
  console.log('Role management page loaded')
})

// 打开添加角色对话框
const openAddRoleDialog = () => {
  dialogTitle.value = '添加角色'
  roleForm.id = 0
  roleForm.name = ''
  roleForm.description = ''
  dialogVisible.value = true
}

// 打开编辑角色对话框
const openEditRoleDialog = (role: any) => {
  dialogTitle.value = '编辑角色'
  roleForm.id = role.id
  roleForm.name = role.name
  roleForm.description = role.description
  dialogVisible.value = true
}

// 保存角色
const saveRole = () => {
  if (roleForm.id === 0) {
    // 添加角色
    const newRole = {
      id: roles.value.length + 1,
      name: roleForm.name,
      description: roleForm.description,
      createTime: new Date().toLocaleString(),
      updateTime: new Date().toLocaleString()
    }
    roles.value.push(newRole)
    ElMessage.success('角色添加成功')
  } else {
    // 编辑角色
    const index = roles.value.findIndex(r => r.id === roleForm.id)
    if (index !== -1) {
      const existingRole = roles.value[index]
      if (existingRole) {
        roles.value[index] = {
          id: existingRole.id,
          name: roleForm.name,
          description: roleForm.description,
          createTime: existingRole.createTime,
          updateTime: new Date().toLocaleString()
        }
        ElMessage.success('角色编辑成功')
      }
    }
  }
  dialogVisible.value = false
}

// 删除角色
const deleteRole = (id: number) => {
  ElMessageBox.confirm('确定要删除这个角色吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    const index = roles.value.findIndex(r => r.id === id)
    if (index !== -1) {
      roles.value.splice(index, 1)
      ElMessage.success('角色删除成功')
    }
  }).catch(() => {
    ElMessage.info('已取消删除')
  })
}

// 分配菜单
const assignMenus = (role: any) => {
  currentRole.value = role
  // 实际项目中这里应该调用API获取角色已分配的菜单ID
  // 这里模拟已分配的菜单
  if (role.id === 1) {
    assignedMenuIds.value = [1, 2, 3, 4, 5, 6, 7, 8]
  } else {
    assignedMenuIds.value = [1, 2, 3, 4, 8]
  }
  menuAssignDialogVisible.value = true
}

// 保存菜单分配
const saveMenuAssignment = () => {
  const checkedKeys = menuTree.value!.getCheckedKeys()
  console.log('Assigned menu IDs:', checkedKeys)
  // 实际项目中这里应该调用API保存菜单分配
  ElMessage.success('菜单分配成功')
  menuAssignDialogVisible.value = false
}

// 分配用户
const assignUsers = (role: any) => {
  currentRole.value = role
  // 实际项目中这里应该调用API获取角色已分配的用户ID
  // 这里模拟已分配的用户
  if (role.id === 1) {
    selectedUserIds.value = [1]
  } else {
    selectedUserIds.value = [2, 3]
  }
  userAssignDialogVisible.value = true
}

// 保存用户分配
const saveUserAssignment = () => {
  // 模拟获取选中项的逻辑
  // 实际项目中应根据Element Plus的正确API使用
  const selection: { id: number }[] = []
  selectedUserIds.value = selection.map(user => user.id)
  console.log('Assigned user IDs:', selectedUserIds.value)
  // 实际项目中这里应该调用API保存用户分配
  ElMessage.success('用户分配成功')
  userAssignDialogVisible.value = false
}
</script>

<style scoped>
.role-management {
  padding: 20px;
}

.el-table {
  margin-top: 20px;
}
</style>