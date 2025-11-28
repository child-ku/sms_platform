import type { ApiResponse, PageParams } from '@/types/system'

// 短信模板接口定义
export interface SmsTemplate {
  id: number
  name: string
  type: 'verification' | 'notification' | 'marketing'
  content: string
  platform: string
  status: 'active' | 'inactive'
  variables: string[] // 模板变量
  description?: string
  createdAt: string
  updatedAt: string
}

// 短信模板表单类型
export interface SmsTemplateForm {
  id?: number
  name: string
  type: 'verification' | 'notification' | 'marketing'
  content: string
  platform: string
  status: 'active' | 'inactive'
  description?: string
}

// 短信模板查询参数
export interface SmsTemplateQuery extends PageParams {
  name?: string
  type?: 'verification' | 'notification' | 'marketing'
  status?: 'active' | 'inactive'
  platform?: string
}

// 短信模板API服务
class SmsTemplateService {
  private baseUrl = '/api/sms-templates'

  // 获取短信模板列表
  async getTemplates(params: SmsTemplateQuery): Promise<ApiResponse<{
    records: SmsTemplate[]
    total: number
    current: number
    size: number
  }>> {
    // 模拟API调用
    return new Promise((resolve) => {
      setTimeout(() => {
        const mockData: SmsTemplate[] = [
          {
            id: 1,
            name: '注册验证码',
            type: 'verification',
            content: '您的注册验证码是：{code}，5分钟内有效，请勿泄露。',
            platform: '阿里云短信',
            status: 'active',
            variables: ['code'],
            description: '用户注册时发送的验证码模板',
            createdAt: '2024-01-15 10:30:00',
            updatedAt: '2024-01-15 10:30:00'
          },
          {
            id: 2,
            name: '登录验证码',
            type: 'verification',
            content: '您的登录验证码是：{code}，3分钟内有效，请勿泄露。',
            platform: '腾讯云短信',
            status: 'active',
            variables: ['code'],
            description: '用户登录时发送的验证码模板',
            createdAt: '2024-01-16 14:20:00',
            updatedAt: '2024-01-16 14:20:00'
          },
          {
            id: 3,
            name: '订单通知',
            type: 'notification',
            content: '您好，您的订单{orderNo}已发货，快递单号：{trackingNo}，请注意查收。',
            platform: '阿里云短信',
            status: 'active',
            variables: ['orderNo', 'trackingNo'],
            description: '订单发货通知模板',
            createdAt: '2024-01-17 09:15:00',
            updatedAt: '2024-01-17 09:15:00'
          },
          {
            id: 4,
            name: '活动推广',
            type: 'marketing',
            content: '限时优惠！{productName}现在仅需{price}元，数量有限，先到先得！',
            platform: '腾讯云短信',
            status: 'inactive',
            variables: ['productName', 'price'],
            description: '营销活动推广模板',
            createdAt: '2024-01-18 11:20:00',
            updatedAt: '2024-01-18 11:20:00'
          }
        ]

        let filteredData = [...mockData]
        
        if (params.name) {
          filteredData = filteredData.filter(item => 
            item.name.toLowerCase().includes(params.name!.toLowerCase())
          )
        }
        
        if (params.type) {
          filteredData = filteredData.filter(item => item.type === params.type)
        }

        if (params.status) {
          filteredData = filteredData.filter(item => item.status === params.status)
        }

        if (params.platform) {
          filteredData = filteredData.filter(item => item.platform === params.platform)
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

  // 创建短信模板
  async createTemplate(data: SmsTemplateForm): Promise<ApiResponse<SmsTemplate>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        const variables = this.extractVariables(data.content)
        const newTemplate: SmsTemplate = {
          id: Date.now(),
          name: data.name,
          type: data.type,
          content: data.content,
          platform: data.platform,
          status: data.status,
          variables: variables,
          description: data.description,
          createdAt: new Date().toLocaleString(),
          updatedAt: new Date().toLocaleString()
        }
        resolve({
          code: 200,
          message: '创建成功',
          data: newTemplate
        })
      }, 300)
    })
  }

  // 更新短信模板
  async updateTemplate(id: number, data: SmsTemplateForm): Promise<ApiResponse<SmsTemplate>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        const variables = this.extractVariables(data.content)
        resolve({
          code: 200,
          message: '更新成功',
          data: {
            id,
            name: data.name,
            type: data.type,
            content: data.content,
            platform: data.platform,
            status: data.status,
            variables: variables,
            description: data.description,
            createdAt: '2024-01-15 10:30:00',
            updatedAt: new Date().toLocaleString()
          }
        })
      }, 300)
    })
  }

  // 删除短信模板
  async deleteTemplate(id: number): Promise<ApiResponse<void>> {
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

  // 批量删除短信模板
  async batchDeleteTemplates(ids: number[]): Promise<ApiResponse<void>> {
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

  // 更新模板状态
  async updateTemplateStatus(id: number, status: 'active' | 'inactive'): Promise<ApiResponse<void>> {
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

  // 测试模板
  async testTemplate(id: number, testData: Record<string, string>): Promise<ApiResponse<{
    success: boolean
    message: string
    content?: string
  }>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: '模板测试完成',
          data: {
            success: Math.random() > 0.2, // 80% 成功率
            message: Math.random() > 0.2 ? '测试成功' : '测试失败，请检查配置',
            content: '测试短信内容预览'
          }
        })
      }, 1000)
    })
  }

  // 提取模板变量
  private extractVariables(content: string): string[] {
    const matches = content.match(/\{([^}]+)\}/g)
    return matches ? matches.map(v => v.slice(1, -1)) : []
  }

  // 获取可用平台列表
  async getAvailablePlatforms(): Promise<ApiResponse<string[]>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: 'success',
          data: ['阿里云短信', '腾讯云短信', '华为云短信', '百度云短信']
        })
      }, 200)
    })
  }
}

export const smsTemplateService = new SmsTemplateService()