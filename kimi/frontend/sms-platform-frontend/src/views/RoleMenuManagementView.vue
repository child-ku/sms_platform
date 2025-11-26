<template>
  <div class="role-menu-management">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>角色菜单关系管理</span>
        </div>
      </template>

      <!-- 角色选择 -->
      <div class="role-selector">
        <span class="selector-label">选择角色：</span>
        <el-select v-model="selectedRoleId" placeholder="请选择角色" @change="handleRoleChange">
          <el-option
            v-for="role in roleList"
            :key="role.id"
            :label="role.name"
            :value="role.id"
          />
        </el-select>
        <el-button 
          type="primary" 
          :disabled="!selectedRoleId"
          @click="handleSave"
          style="margin-left: 20px"
        >
          <el-icon><Check /></el-icon>
          保存权限
        </el-button>
      </div>

      <!-- 菜单权限树 -->
      <div class="menu-tree-container" v-loading="loading">
        <el-tree
          ref="menuTreeRef"
          :data="menuTreeData"
          show-checkbox
          node-key="id"
          :props="treeProps"
          :default-checked-keys="checkedMenuIds"
          @check="handleMenuCheck"
        >
          <template #default="{ node, data }">
            <span class="custom-tree-node">
              <el-icon v-if="data.icon" style="margin-right: 5px">
                <component :is="data.icon" />
              </el-icon>
              <span>{{ data.name }}</span>
              <el-tag 
                :type="getTypeTag(data.type)" 
                size="small" 
                style="margin-left: 10px"
              >
                {{ getTypeLabel(data.type) }}
              </el-tag>
            </span>
          </template>
        </el-tree>
      </div>

      <!-- 权限预览 -->
      <div class="permission-preview" v-if="selectedRoleId">
        <h4>权限预览</h4>
        <el-tag
          v-for="permission in selectedPermissions"
          :key="permission"
          type="info"
          style="margin: 5px"
        >
          {{ permission }}
        </el-tag>
      </div>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import type { ElTree } from 'element-plus'

interface Role {
  id: number
  name: string
  code: string
  description: string
}

interface Menu {
  id: number
  parentId: number | null
  name: string
  icon: string
  type: number
  path: string
  component: string
  permission: string
  sort: number
  status: number
  children?: Menu[]
}

// 角色列表
const roleList = ref<Role[]>([])
const selectedRoleId = ref<number | null>(null)

// 菜单树
const menuTreeRef = ref<InstanceType<typeof ElTree>>()
const menuTreeData = ref<Menu[]>([])
const checkedMenuIds = ref<number[]>([])

// 加载状态
const loading = ref(false)

// 树形配置
const treeProps = {
  children: 'children',
  label: 'name'
}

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

// 模拟菜单数据
const mockMenus: Menu[] = [
  {
    id: 1,
    parentId: null,
    name: '系统管理',
    icon: 'Setting',
    type: 0,
    path: '/system',
    component: '',
    permission: 'system',
    sort: 1,
    status: 1,
    children: [
      {
        id: 2,
        parentId: 1,
        name: '角色管理',
        icon: 'UserFilled',
        type: 1,
        path: '/system/roles',
        component: 'views/system/RoleManagement',
        permission: 'system:role',
        sort: 1,
        status: 1
      },
      {
        id: 3,
        parentId: 1,
        name: '菜单管理',
        icon: 'Menu',
        type: 1,
        path: '/system/menus',
        component: 'views/system/MenuManagement',
        permission: 'system:menu',
        sort: 2,
        status: 1
      },
      {
        id: 4,
        parentId: 1,
        name: '用户管理',
        icon: 'User',
        type: 1,
        path: '/system/users',
        component: 'views/system/UserManagement',
        permission: 'system:user',
        sort: 3,
        status: 1
      }
    ]
  },
  {
    id: 5,
    parentId: null,
    name: '短信平台',
    icon: 'Platform',
    type: 0,
    path: '/sms',
    component: '',
    permission: 'sms',
    sort: 2,
    status: 1,
    children: [
      {
        id: 6,
        parentId: 5,
        name: '平台维护',
        icon: 'Operation',
        type: 1,
        path: '/sms/platforms',
        component: 'views/sms/SmsPlatform',
        permission: 'sms:platform',
        sort: 1,
        status: 1
      },
      {
        id: 7,
        parentId: 5,
        name: '模板维护',
        icon: 'Document',
        type: 1,
        path: '/sms/templates',
        component: 'views/sms/SmsTemplate',
        permission: 'sms:template',
        sort: 2,
        status: 1
      }
    ]
  }
]

// 角色菜单权限映射（模拟数据）
const roleMenuPermissions = ref<Record<number, number[]>>({
  1: [1, 2, 3, 4, 5, 6, 7], // 超级管理员拥有所有权限
  2: [1, 2, 3, 5, 6, 7], // 普通管理员拥有大部分权限
  3: [5, 6, 7] // 普通用户只有短信平台权限
})

// 获取类型标签
const getTypeTag = (type: number) => {
  const tags = ['info', 'primary', 'warning']
  return tags[type]
}

// 获取类型标签
const getTypeLabel = (type: number) => {
  const labels = ['目录', '菜单', '按钮']
  return labels[type]
}

// 选中的权限列表
const selectedPermissions = computed(() => {
  if (!selectedRoleId.value) return []
  
  const checkedNodes = menuTreeRef.value?.getCheckedNodes() || []
  const permissions = checkedNodes
    .filter(node => node.permission)
    .map(node => node.permission)
  
  return [...new Set(permissions)]
})

// 获取角色列表
const fetchRoles = () => {
  // 模拟API调用
  setTimeout(() => {
    roleList.value = mockRoles
  }, 500)
}

// 获取菜单树
const fetchMenuTree = () => {
  // 模拟API调用
  setTimeout(() => {
    menuTreeData.value = mockMenus
  }, 500)
}

// 角色选择变化
const handleRoleChange = (roleId: number) => {
  loading.value = true
  
  // 模拟API调用获取角色权限
  setTimeout(() => {
    const permissions = roleMenuPermissions.value[roleId] || []
    checkedMenuIds.value = permissions
    loading.value = false
  }, 500)
}

// 菜单选择变化
const handleMenuCheck = () => {
  // 可以在这里添加额外的逻辑
}

// 保存权限
const handleSave = () => {
  if (!selectedRoleId.value) {
    ElMessage.warning('请选择角色')
    return
  }
  
  const checkedKeys = menuTreeRef.value?.getCheckedKeys() || []
  const halfCheckedKeys = menuTreeRef.value?.getHalfCheckedKeys() || []
  
  // 合并半选和全选的节点
  const allCheckedKeys = [...checkedKeys, ...halfCheckedKeys]
  
  loading.value = true
  
  // 模拟API调用保存权限
  setTimeout(() => {
    roleMenuPermissions.value[selectedRoleId.value!] = allCheckedKeys as number[]
    loading.value = false
    ElMessage.success('权限保存成功')
  }, 1000)
}

onMounted(() => {
  fetchRoles()
  fetchMenuTree()
})
</script>

<style scoped>
.role-menu-management {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.role-selector {
  margin-bottom: 20px;
  padding: 20px;
  background-color: #f5f5f5;
  border-radius: 4px;
  display: flex;
  align-items: center;
}

.selector-label {
  margin-right: 10px;
  font-weight: bold;
}

.menu-tree-container {
  margin-bottom: 20px;
  padding: 20px;
  background-color: #fafafa;
  border-radius: 4px;
  min-height: 400px;
}

.custom-tree-node {
  display: flex;
  align-items: center;
  font-size: 14px;
}

.permission-preview {
  padding: 20px;
  background-color: #f0f9ff;
  border-radius: 4px;
  border: 1px solid #b3d8ff;
}

.permission-preview h4 {
  margin-top: 0;
  margin-bottom: 15px;
  color: #409eff;
}
</style>