import axios from 'axios'

// 创建Axios实例
const http = axios.create({
  baseURL: 'http://localhost:8003/api', // 后端API地址
  timeout: 10000, // 请求超时时间
})

// 请求拦截器
http.interceptors.request.use(
  (config) => {
    // 可以在这里添加认证信息，比如token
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
http.interceptors.response.use(
  (response) => {
    // 可以在这里统一处理响应数据
    return response.data
  },
  (error) => {
    // 响应错误处理
    console.error('HTTP Error:', error)
    return Promise.reject(error)
  }
)

export default http
