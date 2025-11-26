<template>
  <div class="menu-management">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>菜单管理</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增菜单
          </el-button>
        </div>
      </template>

      <!-- 搜索表单 -->
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="菜单名称">
          <el-input v-model="searchForm.name" placeholder="请输入菜单名称" clearable />
        </el-form-item>
        <el-form-item label="菜单类型">
          <el-select v-model="searchForm.type" placeholder="请选择菜单类型" clearable>
            <el-option label="目录" :value="0" />
            <el-option label="菜单" :value="1" />
            <el-option label="按钮" :value="2" />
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
      <el-table
        :data="menuList"
        row-key="id"
        border
        stripe
        style="width: 100%"
        :tree-props="{ children: 'children', hasChildren: 'hasChildren' }"
      >
        <el-table-column prop="name" label="菜单名称" width="200" />
        <el-table-column prop="icon" label="图标" width="80">
          <template #default="{ row }">
            <el-icon v-if="row.icon">
              <component :is="row.icon" />
            </el-icon>
          </template>
        </el-table-column>
        <el-table-column prop="type" label="类型" width="80">
          <template #default="{ row }">
            <el-tag :type="getTypeTag(row.type)">
              {{ getTypeLabel(row.type) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="path" label="路由路径" />
        <el-table-column prop="component" label="组件路径" />
        <el-table-column prop="sort" label="排序" width="80" />
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'">
              {{ row.status === 1 ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="permission" label="权限标识" />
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
    </el-card>

    <!-- 新增/编辑对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="dialogTitle"
      width="600px"
      @close="handleDialogClose"
    >
      <el-form ref="menuFormRef" :model="menuForm" :rules="menuRules" label-width="100px">
        <el-form-item label="上级菜单" prop="parentId">
          <el-tree-select
            v-model="menuForm.parentId"
            :data="parentMenuOptions"
            :props="{ label: 'name', value: 'id' }"
            placeholder="请选择上级菜单"
            clearable
          />
        </el-form-item>
        <el-form-item label="菜单类型" prop="type">
          <el-radio-group v-model="menuForm.type">
            <el-radio :label="0">目录</el-radio>
            <el-radio :label="1">菜单</el-radio>
            <el-radio :label="2">按钮</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="菜单名称" prop="name">
          <el-input v-model="menuForm.name" placeholder="请输入菜单名称" />
        </el-form-item>
        <el-form-item label="菜单图标" prop="icon">
          <el-input v-model="menuForm.icon" placeholder="请输入菜单图标" />
        </el-form-item>
        <el-form-item label="路由路径" prop="path">
          <el-input v-model="menuForm.path" placeholder="请输入路由路径" />
        </el-form-item>
        <el-form-item label="组件路径" prop="component">
          <el-input v-model="menuForm.component" placeholder="请输入组件路径" />
        </el-form-item>
        <el-form-item label="权限标识" prop="permission">
          <el-input v-model="menuForm.permission" placeholder="请输入权限标识" />
        </el-form-item>
        <el-form-item label="排序" prop="sort">
          <el-input-number v-model="menuForm.sort" :min="0" :max="999" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-radio-group v-model="menuForm.status">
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

interface Menu {
  id: number
  parentId: number | null
  name: string
  icon: string
  type: number // 0:目录, 1:菜单, 2:按钮
  path: string
  component: string
  permission: string
  sort: number
  status: number
  children?: Menu[]
}

interface MenuForm {
  id?: number
  parentId: number | null
  name: string
  icon: string
  type: number
  path: string
  component: string
  permission: string
  sort: number
  status: number
}

// 搜索表单
const searchForm = reactive({
  name: '',
  type: '' as number | ''
})

// 菜单列表
const menuList = ref<Menu[]>([])

// 对话框配置
const dialogVisible = ref(false)
const dialogTitle = ref('')
const isEdit = ref(false)

// 菜单表单
const menuFormRef = ref<FormInstance>()
const menuForm = reactive<MenuForm>({
  parentId: null,
  name: '',
  icon: '',
  type: 0,
  path: '',
  component: '',
  permission: '',
  sort: 0,
  status: 1
})

// 表单验证规则
const menuRules: FormRules = {
  name: [
    { required: true, message: '请输入菜单名称', trigger: 'blur' },
    { min: 2, max: 20, message: '菜单名称长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  type: [
    { required: true, message: '请选择菜单类型', trigger: 'change' }
  ],
  path: [
    { max: 100, message: '路由路径长度不能超过 100 个字符', trigger: 'blur' }
  ],
  component: [
    { max: 100, message: '组件路径长度不能超过 100 个字符', trigger: 'blur' }
  ],
  permission: [
    { max: 50, message: '权限标识长度不能超过 50 个字符', trigger: 'blur' }
  ]
}

// 上级菜单选项
const parentMenuOptions = computed(() => {
  const options = [{ id: null, name: '顶级菜单' }]
  const filterMenus = (menus: Menu[]): Menu[] => {
    return menus.filter(menu => menu.type !== 2) // 过滤掉按钮类型
  }
  options.push(...filterMenus(menuList.value))
  return options
})

// 模拟数据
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

// 获取菜单列表
const fetchMenus = () => {
  // 模拟API调用
  setTimeout(() => {
    menuList.value = mockMenus
  }, 500)
}

// 搜索
const handleSearch = () => {
  fetchMenus()
}

// 重置
const handleReset = () => {
  searchForm.name = ''
  searchForm.type = ''
  fetchMenus()
}

// 新增
const handleAdd = () => {
  dialogTitle.value = '新增菜单'
  isEdit.value = false
  dialogVisible.value = true
}

// 编辑
const handleEdit = (row: Menu) => {
  dialogTitle.value = '编辑菜单'
  isEdit.value = true
  Object.assign(menuForm, row)
  dialogVisible.value = true
}

// 删除
const handleDelete = (row: Menu) => {
  ElMessageBox.confirm(`确定要删除菜单 "${row.name}" 吗？`, '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    ElMessage.success('删除成功')
    fetchMenus()
  }).catch(() => {})
}

// 提交表单
const handleSubmit = async () => {
  if (!menuFormRef.value) return
  
  await menuFormRef.value.validate((valid) => {
    if (valid) {
      ElMessage.success(isEdit.value ? '编辑成功' : '新增成功')
      dialogVisible.value = false
      fetchMenus()
    }
  })
}

// 关闭对话框
const handleDialogClose = () => {
  menuFormRef.value?.resetFields()
  Object.assign(menuForm, {
    parentId: null,
    name: '',
    icon: '',
    type: 0,
    path: '',
    component: '',
    permission: '',
    sort: 0,
    status: 1
  })
}

onMounted(() => {
  fetchMenus()
})
</script>

<style scoped>
.menu-management {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  margin-bottom: 20px;
  padding: 20px;
  background-color: #f5f5f5;
  border-radius: 4px;
}
</style>