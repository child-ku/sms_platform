// 短信平台API工具类

// API基础URL配置
const API_BASE_URL = 'http://localhost:8000/api/v1';

// 通用错误类
export class HttpError extends Error {
  status: number;
  
  constructor(message: string, status: number) {
    super(message);
    this.name = 'HttpError';
    this.status = status;
  }
}

// 分页响应类型
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

// 短信平台类型
export interface SmsPlatform {
  id: number;
  name: string;
  api_url: string;
  api_key: string;
  status: string;
  create_time: string;
  update_time: string;
}

// 短信平台创建/更新请求
export interface SmsPlatformRequest {
  name: string;
  api_url: string;
  api_key: string;
  status: string;
}

// 短信平台API方法
export const smsPlatformApi = {
  // 获取平台列表
  async getPlatforms(
    page: number = 1,
    pageSize: number = 10,
    name?: string,
    status?: string
  ): Promise<PaginatedResponse<SmsPlatform>> {
    const params = new URLSearchParams({
      page: String(page),
      page_size: String(pageSize)
    });
    
    if (name) params.append('name', name);
    if (status) params.append('status', status);
    
    const url = `${API_BASE_URL}/platforms?${params.toString()}`;
    const response = await fetch(url, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json'
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`获取平台列表失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 获取单个平台
  async getPlatform(id: number): Promise<SmsPlatform> {
    const url = `${API_BASE_URL}/platforms/${id}`;
    const response = await fetch(url, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json'
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`获取平台详情失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 创建平台
  async createPlatform(data: SmsPlatformRequest): Promise<SmsPlatform> {
    const url = `${API_BASE_URL}/platforms`;
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(data)
    });
    
    if (!response.ok) {
      throw new HttpError(`创建平台失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 更新平台
  async updatePlatform(id: number, data: Partial<SmsPlatformRequest>): Promise<SmsPlatform> {
    const url = `${API_BASE_URL}/platforms/${id}`;
    const response = await fetch(url, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(data)
    });
    
    if (!response.ok) {
      throw new HttpError(`更新平台失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 删除平台
  async deletePlatform(id: number): Promise<void> {
    const url = `${API_BASE_URL}/platforms/${id}`;
    const response = await fetch(url, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json'
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`删除平台失败: ${response.status}`, response.status);
    }
  }
};
