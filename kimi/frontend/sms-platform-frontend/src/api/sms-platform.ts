import type { ApiResponse, PageParams } from '@/types/system'

// 短信平台接口定义
export interface SmsPlatform {
  id: number
  name: string
  apiUrl: string
  apiKey: string
  apiSecret?: string
  status: 'active' | 'inactive'
  description?: string
  createdAt: string
  updatedAt: string
}

// 短信平台表单类型
export interface SmsPlatformForm {
  id?: number
  name: string
  apiUrl: string
  apiKey: string
  apiSecret?: string
  status: 'active' | 'inactive'
  description?: string
}

// 短信平台查询参数
export interface SmsPlatformQuery extends PageParams {
  name?: string
  status?: 'active' | 'inactive'
}

// 短信平台API服务
class SmsPlatformService {
  private baseUrl = '/api/sms-platforms'

  // 获取短信平台列表
  async getPlatforms(params: SmsPlatformQuery): Promise<ApiResponse<{
    records: SmsPlatform[]
    total: number
    current: number
    size: number
  }>> {
    // 模拟API调用
    return new Promise((resolve) => {
      setTimeout(() => {
        const mockData: SmsPlatform[] = [
          {
            id: 1,
            name: '阿里云短信',
            apiUrl: 'https://dysmsapi.aliyuncs.com',
            apiKey: 'LTAI5tB8xZ9Z1Z1Z1Z1Z1Z1Z',
            apiSecret: 'secret123',
            status: 'active',
            description: '阿里云短信服务平台',
            createdAt: '2024-01-15 10:30:00',
            updatedAt: '2024-01-15 10:30:00'
          },
          {
            id: 2,
            name: '腾讯云短信',
            apiUrl: 'https://sms.tencentcloudapi.com',
            apiKey: 'AKIDZ1Z1Z1Z1Z1Z1Z1Z1Z1Z1Z1Z1Z1',
            apiSecret: 'secret456',
            status: 'active',
            description: '腾讯云短信服务平台',
            createdAt: '2024-01-16 14:20:00',
            updatedAt: '2024-01-16 14:20:00'
          },
          {
            id: 3,
            name: '华为云短信',
            apiUrl: 'https://sms.myhuaweicloud.com',
            apiKey: 'HW123456789',
            apiSecret: 'secret789',
            status: 'inactive',
            description: '华为云短信服务平台',
            createdAt: '2024-01-17 09:15:00',
            updatedAt: '2024-01-17 09:15:00'
          }
        ]

        let filteredData = [...mockData]
        
        if (params.name) {
          filteredData = filteredData.filter(item => 
            item.name.toLowerCase().includes(params.name!.toLowerCase())
          )
        }
        
        if (params.status) {
          filteredData = filteredData.filter(item => item.status === params.status)
        }

        const start = (params.current - 1) * params.size
        const end = start + params.size
        const paginatedData = filteredData.slice(start, end)

        resolve({
          code: 200,
          message: 'success',
          data: {
            records: paginatedData,
            total: filteredData.length,
            current: params.current,
            size: params.size
          }
        })
      }, 500)
    })
  }

  // 创建短信平台
  async createPlatform(data: SmsPlatformForm): Promise<ApiResponse<SmsPlatform>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        const newPlatform: SmsPlatform = {
          id: Date.now(),
          name: data.name,
          apiUrl: data.apiUrl,
          apiKey: data.apiKey,
          apiSecret: data.apiSecret,
          status: data.status,
          description: data.description,
          createdAt: new Date().toLocaleString(),
          updatedAt: new Date().toLocaleString()
        }
        resolve({
          code: 200,
          message: '创建成功',
          data: newPlatform
        })
      }, 300)
    })
  }

  // 更新短信平台
  async updatePlatform(id: number, data: SmsPlatformForm): Promise<ApiResponse<SmsPlatform>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '更新成功',
          data: {
            id,
            name: data.name,
            apiUrl: data.apiUrl,
            apiKey: data.apiKey,
            apiSecret: data.apiSecret,
            status: data.status,
            description: data.description,
            createdAt: '2024-01-15 10:30:00',
            updatedAt: new Date().toLocaleString()
          }
        })
      }, 300)
    })
  }

  // 删除短信平台
  async deletePlatform(id: number): Promise<ApiResponse<void>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '删除成功',
          data: undefined
        })
      }, 300)
    })
  }

  // 批量删除短信平台
  async batchDeletePlatforms(ids: number[]): Promise<ApiResponse<void>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '批量删除成功',
          data: undefined
        })
      }, 500)
    })
  }

  // 更新平台状态
  async updatePlatformStatus(id: number, status: 'active' | 'inactive'): Promise<ApiResponse<void>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '状态更新成功',
          data: undefined
        })
      }, 200)
    })
  }

  // 测试平台连接
  async testPlatformConnection(id: number): Promise<ApiResponse<{
    success: boolean
    message: string
  }>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '连接测试完成',
          data: {
            success: Math.random() > 0.3, // 70% 成功率
            message: Math.random() > 0.3 ? '连接成功' : '连接失败，请检查配置'
          }
        })
      }, 1000)
    })
  }
}

export const smsPlatformService = new SmsPlatformService()