import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import type { User, UserForm, UserSearchParams, PaginatedResponse } from '@/types/system'
import userService, { type LoginRequest, type LoginResponse } from '@/api/user'
import { ElMessage } from 'element-plus'

export const useUserStore = defineStore('user', () => {
  // 状态
  const currentUser = ref<User | null>(null)
  const token = ref<string | null>(null)
  const isAuthenticated = computed(() => !!token.value)
  const users = ref<User[]>([])
  const loading = ref(false)
  const currentPage = ref(1)
  const pageSize = ref(10)
  const total = ref(0)
  const searchParams = ref<UserSearchParams>({
    username: '',
    realName: '',
    email: '',
    status: undefined
  })

  // 计算属性
  const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

  // 用户登录
  const login = async (loginData: LoginRequest) => {
    loading.value = true
    try {
      const response = await userService.login(loginData)
      if (response.success) {
        const loginData = response.data
        token.value = loginData.token
        currentUser.value = loginData.user
        localStorage.setItem('token', loginData.token)
        localStorage.setItem('user', JSON.stringify(loginData.user))
        ElMessage.success('登录成功！')
        return { success: true }
      } else {
        ElMessage.error(response.message || '登录失败')
        return { success: false, message: response.message }
      }
    } catch (error) {
      ElMessage.error('登录失败')
      console.error('Login failed:', error)
      return { success: false, message: '登录失败' }
    } finally {
      loading.value = false
    }
  }

  // 用户登出
  const logout = async () => {
    try {
      await userService.logout()
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      token.value = null
      currentUser.value = null
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      ElMessage.success('已登出')
    }
  }

  // 初始化用户状态
  const initializeAuth = () => {
    const storedToken = localStorage.getItem('token')
    const storedUser = localStorage.getItem('user')
    
    if (storedToken && storedUser) {
      token.value = storedToken
      currentUser.value = JSON.parse(storedUser)
    }
  }

  // 获取用户列表
  const fetchUsers = async (params?: UserSearchParams & { current?: number; pageSize?: number }) => {
    loading.value = true
    try {
      const queryParams = {
        ...searchParams.value,
        ...params,
        current: params?.current || currentPage.value,
        pageSize: params?.pageSize || pageSize.value
      }

      const response = await userService.getUserList(queryParams)
      
      if (response.success) {
        users.value = response.data
        total.value = response.pagination.total
        currentPage.value = response.pagination.current
        pageSize.value = response.pagination.pageSize
      } else {
        ElMessage.error('获取用户列表失败')
      }
    } catch (error) {
      ElMessage.error('获取用户列表失败')
      console.error('Failed to fetch users:', error)
    } finally {
      loading.value = false
    }
  }

  // 创建用户
  const createUser = async (userForm: UserForm) => {
    loading.value = true
    try {
      const response = await userService.createUser(userForm)
      if (response.success) {
        ElMessage.success('用户创建成功')
        await fetchUsers()
        return true
      } else {
        ElMessage.error('用户创建失败')
        return false
      }
    } catch (error) {
      ElMessage.error('用户创建失败')
      console.error('Failed to create user:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 更新用户
  const updateUser = async (id: number, userForm: UserForm) => {
    loading.value = true
    try {
      const response = await userService.updateUser(id, userForm)
      if (response.success) {
        ElMessage.success('用户更新成功')
        await fetchUsers()
        return true
      } else {
        ElMessage.error('用户更新失败')
        return false
      }
    } catch (error) {
      ElMessage.error('用户更新失败')
      console.error('Failed to update user:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 删除用户
  const deleteUser = async (id: number) => {
    loading.value = true
    try {
      const response = await userService.deleteUser(id)
      if (response.success) {
        ElMessage.success('用户删除成功')
        await fetchUsers()
        return true
      } else {
        ElMessage.error('用户删除失败')
        return false
      }
    } catch (error) {
      ElMessage.error('用户删除失败')
      console.error('Failed to delete user:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 批量删除用户
  const batchDeleteUsers = async (ids: number[]) => {
    loading.value = true
    try {
      const response = await userService.batchDeleteUsers(ids)
      if (response.success) {
        ElMessage.success('用户批量删除成功')
        await fetchUsers()
        return true
      } else {
        ElMessage.error('用户批量删除失败')
        return false
      }
    } catch (error) {
      ElMessage.error('用户批量删除失败')
      console.error('Failed to batch delete users:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 重置用户密码
  const resetUserPassword = async (id: number, newPassword: string) => {
    loading.value = true
    try {
      const response = await userService.resetPassword(id, newPassword)
      if (response.success) {
        ElMessage.success('密码重置成功')
        return true
      } else {
        ElMessage.error('密码重置失败')
        return false
      }
    } catch (error) {
      ElMessage.error('密码重置失败')
      console.error('Failed to reset password:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 更新用户状态
const updateUserStatus = async (id: number, status: number) => {
  loading.value = true
  try {
    const response = await userService.updateUserStatus(id, status)
    if (response.success) {
      ElMessage.success('用户状态更新成功')
      await fetchUsers()
      return true
    } else {
      ElMessage.error(response.message || '用户状态更新失败')
      return false
    }
  } catch (error) {
    ElMessage.error('用户状态更新失败')
    console.error('Failed to update user status:', error)
    return false
  } finally {
    loading.value = false
  }
}

  // 导出用户
  const exportUsers = async () => {
    loading.value = true
    try {
      const response = await userService.exportUsers(searchParams.value)
      if (response.success && response.data) {
        const blob = new Blob([response.data], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' })
        const url = window.URL.createObjectURL(blob)
        const link = document.createElement('a')
        link.href = url
        link.download = `用户列表_${new Date().toLocaleDateString()}.xlsx`
        document.body.appendChild(link)
        link.click()
        document.body.removeChild(link)
        window.URL.revokeObjectURL(url)
        ElMessage.success('导出成功')
        return true
      } else {
        ElMessage.error(response.message || '导出失败')
        return false
      }
    } catch (error) {
      ElMessage.error('导出失败')
      console.error('Failed to export users:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 导入用户
  const importUsers = async (file: File) => {
    loading.value = true
    try {
      const response = await userService.importUsers(file)
      if (response.success) {
        ElMessage.success('导入成功')
        await fetchUsers()
        return true
      } else {
        ElMessage.error(response.message || '导入失败')
        return false
      }
    } catch (error) {
      ElMessage.error('导入失败')
      console.error('Failed to import users:', error)
      return false
    } finally {
      loading.value = false
    }
  }

  // 设置搜索参数
  const setSearchParams = (params: UserSearchParams) => {
    searchParams.value = { ...searchParams.value, ...params }
  }

  // 重置搜索参数
  const resetSearchParams = () => {
    searchParams.value = {
      username: '',
      realName: '',
      email: '',
      status: undefined
    }
  }

  // 设置分页参数
  const setPagination = (current: number, size: number) => {
    currentPage.value = current
    pageSize.value = size
  }

  // 重置存储
  const resetStore = () => {
    users.value = []
    loading.value = false
    currentPage.value = 1
    pageSize.value = 10
    total.value = 0
    resetSearchParams()
  }

  return {
    // 状态
    currentUser,
    token,
    isAuthenticated,
    users,
    loading,
    currentPage,
    pageSize,
    total,
    searchParams,
    
    // 计算属性
    totalPages,
    
    // 方法
    login,
    logout,
    initializeAuth,
    fetchUsers,
    createUser,
    updateUser,
    deleteUser,
    batchDeleteUsers,
    resetUserPassword,
    updateUserStatus,
    exportUsers,
    importUsers,
    setSearchParams,
    resetSearchParams,
    setPagination,
    resetStore
  }
})