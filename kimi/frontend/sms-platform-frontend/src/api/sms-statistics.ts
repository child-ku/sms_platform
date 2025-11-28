import type { ApiResponse, PageParams } from '@/types/system'

// 短信发送统计接口定义
export interface SmsDailyStats {
  date: string
  totalCount: number
  successCount: number
  failureCount: number
  successRate: number
  platformStats: {
    platform: string
    count: number
    successCount: number
    failureCount: number
  }[]
}

// 短信发送明细接口定义
export interface SmsDetail {
  id: number
  phone: string
  content: string
  platform: string
  template: string
  status: 'success' | 'failure' | 'pending'
  sendTime: string
  responseTime?: string
  errorMessage?: string
  costTime?: number // 发送耗时（毫秒）
}

// 短信统计查询参数
export interface SmsStatsQuery extends PageParams {
  startDate?: string
  endDate?: string
  platform?: string
  status?: 'success' | 'failure' | 'pending'
  phone?: string
}

// 短信统计图表数据
export interface SmsChartData {
  dates: string[]
  totalCounts: number[]
  successCounts: number[]
  failureCounts: number[]
  successRates: number[]
}

// 短信统计API服务
class SmsStatisticsService {
  private baseUrl = '/api/sms-statistics'

  // 获取每日发送统计
  async getDailyStats(startDate: string, endDate: string): Promise<ApiResponse<SmsDailyStats[]>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        const mockData: SmsDailyStats[] = []
        const start = new Date(startDate)
        const end = new Date(endDate)
        
        for (let d = new Date(start); d <= end; d.setDate(d.getDate() + 1)) {
          const dateStr = d.toISOString().split('T')[0]
          const totalCount = Math.floor(Math.random() * 500) + 100
          const successCount = Math.floor(totalCount * (0.85 + Math.random() * 0.1))
          const failureCount = totalCount - successCount
          const successRate = Number(((successCount / totalCount) * 100).toFixed(2))
          
          mockData.push({
            date: dateStr,
            totalCount,
            successCount,
            failureCount,
            successRate,
            platformStats: [
              {
                platform: '阿里云短信',
                count: Math.floor(totalCount * 0.6),
                successCount: Math.floor(successCount * 0.6),
                failureCount: Math.floor(failureCount * 0.6)
              },
              {
                platform: '腾讯云短信',
                count: Math.floor(totalCount * 0.3),
                successCount: Math.floor(successCount * 0.3),
                failureCount: Math.floor(failureCount * 0.3)
              },
              {
                platform: '华为云短信',
                count: Math.floor(totalCount * 0.1),
                successCount: Math.floor(successCount * 0.1),
                failureCount: Math.floor(failureCount * 0.1)
              }
            ]
          })
        }
        
        resolve({
          code: 200,
          message: 'success',
          data: mockData,
          success: true
        })
      }, 500)
    })
  }

  // 获取短信发送明细
  async getSmsDetails(params: SmsStatsQuery): Promise<ApiResponse<{
    records: SmsDetail[]
    total: number
    current: number
    size: number
  }>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        const mockData: SmsDetail[] = []
        const totalRecords = 200
        
        for (let i = 0; i < totalRecords; i++) {
          const platforms = ['阿里云短信', '腾讯云短信', '华为云短信']
          const templates = ['注册验证码', '登录验证码', '订单通知', '活动推广']
          const statuses: ('success' | 'failure' | 'pending')[] = ['success', 'failure', 'pending']
          
          const status = statuses[Math.floor(Math.random() * statuses.length)]
          const sendTime = new Date(Date.now() - Math.random() * 7 * 24 * 60 * 60 * 1000)
          
          mockData.push({
            id: i + 1,
            phone: `138${Math.floor(Math.random() * 100000000).toString().padStart(8, '0')}`,
            content: `您的验证码是：${Math.floor(Math.random() * 1000000).toString().padStart(6, '0')}，5分钟内有效。`,
            platform: platforms[Math.floor(Math.random() * platforms.length)],
            template: templates[Math.floor(Math.random() * templates.length)],
            status,
            sendTime: sendTime.toLocaleString(),
            responseTime: status !== 'pending' ? new Date(sendTime.getTime() + Math.random() * 5000).toLocaleString() : undefined,
            errorMessage: status === 'failure' ? '发送失败：网络超时' : undefined,
            costTime: status !== 'pending' ? Math.floor(Math.random() * 3000) + 100 : undefined
          })
        }

        let filteredData = [...mockData]
        
        // 根据查询参数过滤数据
        if (params.startDate && params.endDate) {
          filteredData = filteredData.filter(item => {
            const itemDate = new Date(item.sendTime).toISOString().split('T')[0]
            return itemDate >= params.startDate! && itemDate <= params.endDate!
          })
        }
        
        if (params.platform) {
          filteredData = filteredData.filter(item => item.platform === params.platform)
        }
        
        if (params.status) {
          filteredData = filteredData.filter(item => item.status === params.status)
        }
        
        if (params.phone) {
          filteredData = filteredData.filter(item => item.phone.includes(params.phone!))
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
          },
          success: true
        })
      }, 500)
    })
  }

  // 获取图表数据
  async getChartData(startDate: string, endDate: string): Promise<ApiResponse<SmsChartData>> {
    const response = await this.getDailyStats(startDate, endDate)
    const dailyStats = response.data
    
    const chartData: SmsChartData = {
      dates: dailyStats.map(stat => stat.date),
      totalCounts: dailyStats.map(stat => stat.totalCount),
      successCounts: dailyStats.map(stat => stat.successCount),
      failureCounts: dailyStats.map(stat => stat.failureCount),
      successRates: dailyStats.map(stat => stat.successRate)
    }
    
    return {
      code: 200,
      message: 'success',
      data: chartData,
      success: true
    }
  }

  // 导出统计数据
  async exportStats(startDate: string, endDate: string): Promise<ApiResponse<string>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({
          code: 200,
          message: 'success',
          data: `sms-statistics-${startDate}-to-${endDate}.xlsx`,
          success: true
        })
      }, 1000)
    })
  }

  // 获取平台发送量排名
  async getPlatformRanking(startDate: string, endDate: string): Promise<ApiResponse<{
    platform: string
    totalCount: number
    successCount: number
    successRate: number
  }[]>> {
    return new Promise((resolve) => {
      setTimeout(() => {
        const platforms = ['阿里云短信', '腾讯云短信', '华为云短信']
        const ranking = platforms.map(platform => {
          const totalCount = Math.floor(Math.random() * 5000) + 1000
          const successCount = Math.floor(totalCount * (0.85 + Math.random() * 0.1))
          const successRate = Number(((successCount / totalCount) * 100).toFixed(2))
          
          return {
            platform,
            totalCount,
            successCount,
            successRate
          }
        })
        
        resolve({
          code: 200,
          message: 'success',
          data: ranking.sort((a, b) => b.totalCount - a.totalCount),
          success: true
        })
      }, 500)
    })
  }
}

export const smsStatisticsService = new SmsStatisticsService()