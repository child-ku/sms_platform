import axios from 'axios'

// 创建axios实例
const api = axios.create({
  baseURL: 'http://localhost:8000', // 后端API地址
  timeout: 10000, // 请求超时时间
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    // 可以在这里添加认证信息，如token
    // const token = localStorage.getItem('token')
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`
    // }
    return config
  },
  (error) => {
    // 请求错误处理
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    // 可以在这里统一处理响应数据
    return response.data
  },
  (error) => {
    // 响应错误处理
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

// 用户管理相关API
const userApi = {
  // 获取用户列表
  getUsers: (params: any) => api.get('/users', { params }),
  
  // 获取用户详情
  getUser: (id: number) => api.get(`/users/${id}`),
  
  // 创建用户
  createUser: (data: any) => api.post('/users', data),
  
  // 更新用户
  updateUser: (id: number, data: any) => api.put(`/users/${id}`, data),
  
  // 删除用户
  deleteUser: (id: number) => api.delete(`/users/${id}`),
}

// 角色管理相关API
const roleApi = {
  // 获取角色列表
  getRoles: (params: any) => api.get('/roles', { params }),
  
  // 获取角色详情
  getRole: (id: number) => api.get(`/roles/${id}`),
  
  // 创建角色
  createRole: (data: any) => api.post('/roles', data),
  
  // 更新角色
  updateRole: (id: number, data: any) => api.put(`/roles/${id}`, data),
  
  // 删除角色
  deleteRole: (id: number) => api.delete(`/roles/${id}`),
}

export { userApi, roleApi }
export default api