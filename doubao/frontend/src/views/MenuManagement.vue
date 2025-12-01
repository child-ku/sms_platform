<template>
  <div class="menu-management">
    <h2>菜单管理</h2>
    <el-button type="primary" @click="openAddMenuDialog">添加菜单</el-button>
    <el-table :data="menuList" border style="width: 100%; margin-top: 20px;">
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="菜单名称" />
      <el-table-column prop="path" label="菜单路径" />
      <el-table-column prop="icon" label="菜单图标" />
      <el-table-column prop="parentName" label="父菜单" />
      <el-table-column prop="sort" label="排序" width="80" />
      <el-table-column prop="createTime" label="创建时间" width="180" />
      <el-table-column prop="updateTime" label="更新时间" width="180" />
      <el-table-column label="操作" width="200">
        <template #default="scope">
          <el-button type="primary" size="small" @click="openEditMenuDialog(scope.row)">编辑</el-button>
          <el-button type="danger" size="small" @click="deleteMenu(scope.row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 添加/编辑菜单对话框 -->
    <el-dialog :title="dialogTitle" :visible.sync="dialogVisible" width="400px">
      <el-form :model="menuForm" :rules="menuRules" ref="menuFormRef" label-width="100px">
        <el-form-item label="菜单名称" prop="name">
          <el-input v-model="menuForm.name" placeholder="请输入菜单名称" />
        </el-form-item>
        <el-form-item label="菜单路径" prop="path">
          <el-input v-model="menuForm.path" placeholder="请输入菜单路径" />
        </el-form-item>
        <el-form-item label="菜单图标" prop="icon">
          <el-input v-model="menuForm.icon" placeholder="请输入菜单图标（如House）" />
        </el-form-item>
        <el-form-item label="父菜单" prop="parentId">
          <el-select v-model="menuForm.parentId" placeholder="请选择父菜单">
            <el-option label="无" value="0" />
            <el-option
              v-for="menu in menus"
              :key="menu.id"
              :label="menu.name"
              :value="menu.id"
              :disabled="menuForm.id && menu.id === menuForm.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="排序" prop="sort">
          <el-input v-model.number="menuForm.sort" placeholder="请输入排序号" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="saveMenu">确定</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import type { FormInstance } from 'element-plus'

// 菜单列表数据
const menus = ref([
  {
    id: 1,
    name: '首页',
    path: '/dashboard',
    icon: 'House',
    parentId: 0,
    parentName: '无',
    sort: 1,
    createTime: '2023-01-01 10:00:00',
    updateTime: '2023-01-01 10:00:00'
  },
  {
    id: 2,
    name: '短信管理',
    path: '/sms',
    icon: 'Message',
    parentId: 0,
    parentName: '无',
    sort: 2,
    createTime: '2023-01-01 10:30:00',
    updateTime: '2023-01-01 10:30:00'
  },
  {
    id: 3,
    name: '短信平台维护',
    path: '/dashboard/sms-platform',
    icon: 'Setting',
    parentId: 2,
    parentName: '短信管理',
    sort: 1,
    createTime: '2023-01-01 10:40:00',
    updateTime: '2023-01-01 10:40:00'
  },
  {
    id: 4,
    name: '短信模板维护',
    path: '/dashboard/sms-template',
    icon: 'Document',
    parentId: 2,
    parentName: '短信管理',
    sort: 2,
    createTime: '2023-01-01 10:50:00',
    updateTime: '2023-01-01 10:50:00'
  },
  {
    id: 9,
    name: '短信应用管理',
    path: '/dashboard/sms-application',
    icon: 'Apps',
    parentId: 2,
    parentName: '短信管理',
    sort: 3,
    createTime: '2023-01-01 11:00:00',
    updateTime: '2023-01-01 11:00:00'
  },
  {
    id: 5,
    name: '系统管理',
    path: '/system',
    icon: 'Setting',
    parentId: 0,
    parentName: '无',
    sort: 3,
    createTime: '2023-01-01 11:00:00',
    updateTime: '2023-01-01 11:00:00'
  },
  {
    id: 6,
    name: '角色管理',
    path: '/dashboard/role-management',
    icon: 'User',
    parentId: 5,
    parentName: '系统管理',
    sort: 1,
    createTime: '2023-01-01 11:10:00',
    updateTime: '2023-01-01 11:10:00'
  },
  {
    id: 7,
    name: '菜单管理',
    path: '/dashboard/menu-management',
    icon: 'Menu',
    parentId: 5,
    parentName: '系统管理',
    sort: 2,
    createTime: '2023-01-01 11:20:00',
    updateTime: '2023-01-01 11:20:00'
  },
  {
    id: 8,
    name: '操作日志',
    path: '/dashboard/operation-log',
    icon: 'Clock',
    parentId: 0,
    parentName: '无',
    sort: 4,
    createTime: '2023-01-01 11:30:00',
    updateTime: '2023-01-01 11:30:00'
  }
])

// 扁平化菜单列表用于表格显示
const menuList = ref([...menus.value])

// 对话框状态
const dialogVisible = ref(false)
const dialogTitle = ref('添加菜单')

// 表单相关
const menuFormRef = ref<FormInstance>()
const menuRules = {
  name: [
    { required: true, message: '请输入菜单名称', trigger: 'blur' },
    { min: 2, max: 20, message: '菜单名称长度在 2 到 20 个字符', trigger: 'blur' }
  ],
  path: [
    { max: 100, message: '菜单路径不能超过100个字符', trigger: 'blur' }
  ],
  icon: [
    { max: 20, message: '菜单图标不能超过20个字符', trigger: 'blur' }
  ],
  sort: [
    { type: 'number', min: 1, max: 999, message: '排序号必须是1-999之间的数字', trigger: 'blur' }
  ]
}

// 菜单表单
const menuForm = reactive({
  id: 0,
  name: '',
  path: '',
  icon: '',
  parentId: 0,
  sort: 1
})

// 页面加载时获取菜单列表
onMounted(() => {
  // 实际项目中这里应该调用API获取数据
  console.log('Menu management page loaded')
})

// 打开添加菜单对话框
const openAddMenuDialog = () => {
  dialogTitle.value = '添加菜单'
  menuForm.id = 0
  menuForm.name = ''
  menuForm.path = ''
  menuForm.icon = ''
  menuForm.parentId = 0
  menuForm.sort = 1
  dialogVisible.value = true
}

// 打开编辑菜单对话框
const openEditMenuDialog = (menu: any) => {
  dialogTitle.value = '编辑菜单'
  menuForm.id = menu.id
  menuForm.name = menu.name
  menuForm.path = menu.path
  menuForm.icon = menu.icon
  menuForm.parentId = menu.parentId
  menuForm.sort = menu.sort
  dialogVisible.value = true
}

// 保存菜单
const saveMenu = () => {
  const parentName = menus.value.find(m => m.id === menuForm.parentId)?.name || '无'
  if (menuForm.id === 0) {
    // 添加菜单
    const newMenu = {
      id: menus.value.length + 1,
      name: menuForm.name,
      path: menuForm.path,
      icon: menuForm.icon,
      parentId: menuForm.parentId,
      parentName: parentName,
      sort: menuForm.sort,
      createTime: new Date().toLocaleString(),
      updateTime: new Date().toLocaleString()
    }
    menus.value.push(newMenu)
    menuList.value.push(newMenu)
    ElMessage.success('菜单添加成功')
  } else {
    // 编辑菜单
    const index = menus.value.findIndex(m => m.id === menuForm.id)
    if (index !== -1) {
      const existingMenu = menus.value[index]
      if (existingMenu) {
        menus.value[index] = {
          id: existingMenu.id,
          name: menuForm.name,
          path: menuForm.path,
          icon: menuForm.icon,
          parentId: menuForm.parentId,
          parentName: parentName,
          sort: menuForm.sort,
          createTime: existingMenu.createTime,
          updateTime: new Date().toLocaleString()
        }
      }
      // 更新扁平化列表
      const tableIndex = menuList.value.findIndex(m => m.id === menuForm.id)
      if (tableIndex !== -1) {
        const updatedMenu = menus.value[index]
        if (updatedMenu) {
          menuList.value[tableIndex] = {
            id: updatedMenu.id,
            name: updatedMenu.name,
            path: updatedMenu.path,
            icon: updatedMenu.icon,
            parentId: updatedMenu.parentId,
            parentName: updatedMenu.parentName,
            sort: updatedMenu.sort,
            createTime: updatedMenu.createTime,
            updateTime: updatedMenu.updateTime
          }
        }
      }
      ElMessage.success('菜单编辑成功')
    }
  }
  dialogVisible.value = false
}

// 删除菜单
const deleteMenu = (id: number) => {
  // 检查是否有子菜单
  const hasChildren = menus.value.some(m => m.parentId === id)
  if (hasChildren) {
    ElMessage.error('请先删除该菜单的所有子菜单')
    return
  }

  ElMessageBox.confirm('确定要删除这个菜单吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(() => {
    const index = menus.value.findIndex(m => m.id === id)
    if (index !== -1) {
      menus.value.splice(index, 1)
      const tableIndex = menuList.value.findIndex(m => m.id === id)
      if (tableIndex !== -1) {
        menuList.value.splice(tableIndex, 1)
      }
      ElMessage.success('菜单删除成功')
    }
  }).catch(() => {
    ElMessage.info('已取消删除')
  })
}
</script>

<style scoped>
.menu-management {
  padding: 20px;
}

.el-table {
  margin-top: 20px;
}
</style>