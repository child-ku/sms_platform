import type { User, UserForm, UserSearchParams, PaginatedResponse, ApiResponse } from '@/types/system'

// 登录请求参数
export interface LoginRequest {
  username: string
  password: string
  captcha: string
  captchaId?: string
}

// 登录响应
export interface LoginResponse {
  token: string
  user: User
}

// 验证码响应
export interface CaptchaResponse {
  captchaId: string
  captchaImage: string // base64编码的图片
}

// 用户管理API服务
class UserService {
  private baseUrl = '/api/users'

  /**
   * 获取验证码
   */
  async getCaptcha(): Promise<ApiResponse<CaptchaResponse>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch('/api/captcha')
    // const data = await response.json()
    // return data

    // 模拟验证码数据
    return new Promise(resolve => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: 'success',
          data: {
            captchaId: 'captcha-' + Date.now(),
            captchaImage: '' // 使用本地生成的验证码，不需要base64图片
          },
          success: true
        })
      }, 200)
    })
  }

  /**
   * 用户登录
   */
  async login(loginData: LoginRequest): Promise<ApiResponse<LoginResponse>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch('/api/login', {
    //   method: 'POST',
    //   headers: {
    //     'Content-Type': 'application/json'
    //   },
    //   body: JSON.stringify(loginData)
    // })
    // const data = await response.json()
    // return data

    // 模拟登录逻辑
    return new Promise(resolve => {
      setTimeout(() => {
        // 模拟验证码验证失败
        if (loginData.captcha !== '1234') {
          resolve({
            code: 400,
            message: '验证码错误',
            data: {} as LoginResponse,
            success: false
          })
          return
        }

        // 模拟用户名密码验证
        if (loginData.username === 'admin' && loginData.password === '123456') {
          const mockUser: User = {
            id: 1,
            username: 'admin',
            realName: '超级管理员',
            email: 'admin@example.com',
            phone: '13800138000',
            status: 1,
            createTime: '2024-01-01 10:00:00',
            updateTime: '2024-01-01 10:00:00'
          }

          resolve({
            code: 200,
            message: '登录成功',
            data: {
              token: 'mock-token-' + Date.now(),
              user: mockUser
            },
            success: true
          })
        } else {
          resolve({
            code: 401,
            message: '用户名或密码错误',
            data: {} as LoginResponse,
            success: false
          })
        }
      }, 1000)
    })
  }

  /**
   * 用户登出
   */
  async logout(): Promise<ApiResponse<void>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch('/api/logout', {
    //   method: 'POST'
    // })
    // const data = await response.json()
    // return data

    return new Promise(resolve => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '登出成功',
          data: undefined as any,
          success: true
        })
      }, 200)
    })
  }

  /**
   * 获取用户列表
   */
  async getUserList(params: UserSearchParams & { current: number; pageSize: number }): Promise<PaginatedResponse<User>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(`${this.baseUrl}?${new URLSearchParams(params as any)}`)
    // const data = await response.json()
    // return data

    // 模拟数据
    const mockUsers: User[] = [
      {
        id: 1,
        username: 'admin',
        realName: '超级管理员',
        email: 'admin@example.com',
        phone: '13800138000',
        status: 1,
        createTime: '2024-01-01 10:00:00',
        updateTime: '2024-01-01 10:00:00'
      },
      {
        id: 2,
        username: 'user1',
        realName: '张三',
        email: 'user1@example.com',
        phone: '13900139000',
        status: 1,
        createTime: '2024-01-02 10:00:00',
        updateTime: '2024-01-02 10:00:00'
      },
      {
        id: 3,
        username: 'user2',
        realName: '李四',
        email: 'user2@example.com',
        phone: '13700137000',
        status: 0,
        createTime: '2024-01-03 10:00:00',
        updateTime: '2024-01-03 10:00:00'
      }
    ]

    // 模拟分页和搜索
    let filteredData = mockUsers

    if (params.username) {
      filteredData = filteredData.filter(user => 
        user.username.includes(params.username!)
      )
    }

    if (params.realName) {
      filteredData = filteredData.filter(user => 
        user.realName.includes(params.realName!)
      )
    }

    if (params.email) {
      filteredData = filteredData.filter(user => 
        user.email.includes(params.email!)
      )
    }

    if (params.status !== undefined) {
      filteredData = filteredData.filter(user => 
        user.status === params.status
      )
    }

    const start = (params.current - 1) * params.pageSize
    const end = start + params.pageSize
    
    return {
      data: filteredData.slice(start, end),
      pagination: {
        current: params.current,
        pageSize: params.pageSize,
        total: filteredData.length,
        pages: Math.ceil(filteredData.length / params.pageSize)
      }
    }
  }

  /**
   * 获取用户详情
   */
  async getUserById(id: number): Promise<ApiResponse<User>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(`${this.baseUrl}/${id}`)
    // const data = await response.json()
    // return data

    // 模拟数据
    const mockUser: User = {
      id: id,
      username: 'testuser',
      realName: '测试用户',
      email: 'test@example.com',
      phone: '13800138000',
      status: 1,
      createTime: '2024-01-01 10:00:00',
      updateTime: '2024-01-01 10:00:00'
    }

    return {
      code: 200,
      message: 'success',
      data: mockUser,
      success: true
    }
  }

  /**
   * 创建用户
   */
  async createUser(userForm: UserForm): Promise<ApiResponse<User>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(this.baseUrl, {
    //   method: 'POST',
    //   headers: {
    //     'Content-Type': 'application/json'
    //   },
    //   body: JSON.stringify(userForm)
    // })
    // const data = await response.json()
    // return data

    // 模拟数据
    const newUser: User = {
      id: Math.floor(Math.random() * 1000) + 100,
      username: userForm.username,
      realName: userForm.realName,
      email: userForm.email,
      phone: userForm.phone,
      status: userForm.status,
      createTime: new Date().toLocaleString('zh-CN').replace(/\//g, '-'),
      updateTime: new Date().toLocaleString('zh-CN').replace(/\//g, '-')
    }

    return {
      code: 200,
      message: '用户创建成功',
      data: newUser,
      success: true
    }
  }

  /**
   * 更新用户
   */
  async updateUser(id: number, userForm: UserForm): Promise<ApiResponse<User>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(`${this.baseUrl}/${id}`, {
    //   method: 'PUT',
    //   headers: {
    //     'Content-Type': 'application/json'
    //   },
    //   body: JSON.stringify(userForm)
    // })
    // const data = await response.json()
    // return data

    // 模拟数据
    const updatedUser: User = {
      id: id,
      username: userForm.username,
      realName: userForm.realName,
      email: userForm.email,
      phone: userForm.phone,
      status: userForm.status,
      createTime: '2024-01-01 10:00:00',
      updateTime: new Date().toLocaleString('zh-CN').replace(/\//g, '-')
    }

    return {
      code: 200,
      message: '用户更新成功',
      data: updatedUser,
      success: true
    }
  }

  /**
   * 删除用户
   */
  async deleteUser(id: number): Promise<ApiResponse<void>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(`${this.baseUrl}/${id}`, {
    //   method: 'DELETE'
    // })
    // const data = await response.json()
    // return data

    // 模拟数据
    return {
      code: 200,
      message: '用户删除成功',
      data: undefined as any,
      success: true
    }
  }

  /**
   * 批量删除用户
   */
  async batchDeleteUsers(ids: number[]): Promise<ApiResponse<void>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(`${this.baseUrl}/batch`, {
    //   method: 'DELETE',
    //   headers: {
    //     'Content-Type': 'application/json'
    //   },
    //   body: JSON.stringify({ ids })
    // })
    // const data = await response.json()
    // return data

    // 模拟数据
    return {
      code: 200,
      message: '用户批量删除成功',
      data: undefined as any,
      success: true
    }
  }

  /**
   * 重置用户密码
   */
  async resetPassword(id: number, newPassword: string): Promise<ApiResponse<void>> {
    // TODO: 替换为真实的API调用
    // const response = await fetch(`${this.baseUrl}/${id}/reset-password`, {
    //   method: 'POST',
    //   headers: {
    //     'Content-Type': 'application/json'
    //   },
    //   body: JSON.stringify({ newPassword })
    // })
    // const data = await response.json()
    // return data

    // 模拟数据
    return {
      code: 200,
      message: '密码重置成功',
      data: undefined as any,
      success: true
    }
  }

  /**
   * 修改用户状态
   */
  async updateUserStatus(id: number, status: number): Promise<ApiResponse<void>> {
    try {
      // 模拟API调用
      return new Promise(resolve => {
        setTimeout(() => {
          resolve({
            success: true,
            message: '用户状态更新成功'
          })
        }, 500)
      })
    } catch (error) {
      return {
        success: false,
        message: '用户状态更新失败'
      }
    }
  }

  /**
   * 批量删除用户
   */
  async batchDeleteUsers(ids: number[]): Promise<ApiResponse<void>> {
    try {
      // 模拟API调用
      return new Promise(resolve => {
        setTimeout(() => {
          resolve({
            success: true,
            message: '批量删除成功'
          })
        }, 800)
      })
    } catch (error) {
      return {
        success: false,
        message: '批量删除失败'
      }
    }
  }

  /**
   * 导出用户
   */
  async exportUsers(params: UserSearchParams): Promise<ApiResponse<Blob>> {
    try {
      // 模拟导出数据
      return new Promise(resolve => {
        setTimeout(() => {
          // 创建模拟的Excel文件数据
          const mockData = new Blob(['mock excel data'], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' })
          resolve({
            success: true,
            message: '导出成功',
            data: mockData
          })
        }, 1000)
      })
    } catch (error) {
      return {
        success: false,
        message: '导出失败'
      }
    }
  }

  /**
   * 导入用户
   */
  async importUsers(file: File): Promise<ApiResponse<void>> {
    try {
      // 模拟API调用
      return new Promise(resolve => {
        setTimeout(() => {
          resolve({
            success: true,
            message: '导入成功'
          })
        }, 1500)
      })
    } catch (error) {
      return {
        success: false,
        message: '导入失败'
      }
    }
  }
}

export default new UserService()