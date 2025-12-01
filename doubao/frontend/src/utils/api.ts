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

// 用户类型定义
export interface User {
  id: number;
  username: string;
  email: string;
  phone: string;
  roleName: string;
  status: string;
  createTime: string;
  updateTime: string;
}

// 用户登录请求
export interface UserLoginRequest {
  username: string;
  password: string;
}

// 用户登录响应
export interface UserLoginResponse {
  access_token: string;
  token_type: string;
  user: User;
}

// 用户创建/更新请求
export interface UserRequest {
  username: string;
  email: string;
  phone: string;
  password?: string;
  status: string;
}

// 用户管理API方法
export const userApi = {
  // 用户登录
  async login(data: UserLoginRequest): Promise<UserLoginResponse> {
    const url = `${API_BASE_URL}/users/login`;
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(data)
    });
    
    if (!response.ok) {
      throw new HttpError(`登录失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  // 获取用户列表
  async getUsers(
    page: number = 1,
    pageSize: number = 10,
    username?: string,
    status?: string
  ): Promise<PaginatedResponse<User>> {
    const params = new URLSearchParams({
      page: String(page),
      page_size: String(pageSize)
    });
    
    if (username) params.append('username', username);
    if (status) params.append('status', status);
    
    const url = `${API_BASE_URL}/users?${params.toString()}`;
    const response = await fetch(url, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`获取用户列表失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 获取单个用户
  async getUser(id: number): Promise<User> {
    const url = `${API_BASE_URL}/users/${id}`;
    const response = await fetch(url, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`获取用户详情失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 创建用户
  async createUser(data: UserRequest): Promise<User> {
    const url = `${API_BASE_URL}/users`;
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(data)
    });
    
    if (!response.ok) {
      throw new HttpError(`创建用户失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 更新用户
  async updateUser(id: number, data: Partial<UserRequest>): Promise<User> {
    const url = `${API_BASE_URL}/users/${id}`;
    const response = await fetch(url, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify(data)
    });
    
    if (!response.ok) {
      throw new HttpError(`更新用户失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 删除用户
  async deleteUser(id: number): Promise<void> {
    const url = `${API_BASE_URL}/users/${id}`;
    const response = await fetch(url, {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`删除用户失败: ${response.status}`, response.status);
    }
  },
  
  // 切换用户状态
  async toggleUserStatus(id: number, status: string): Promise<User> {
    const url = `${API_BASE_URL}/users/${id}/status`;
    const response = await fetch(url, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify({ status })
    });
    
    if (!response.ok) {
      throw new HttpError(`更新用户状态失败: ${response.status}`, response.status);
    }
    
    return await response.json();
  },
  
  // 分配角色
  async assignRoles(userId: number, roleIds: number[]): Promise<void> {
    const url = `${API_BASE_URL}/users/${userId}/roles`;
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      },
      body: JSON.stringify({ role_ids: roleIds })
    });
    
    if (!response.ok) {
      throw new HttpError(`分配角色失败: ${response.status}`, response.status);
    }
  }
};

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
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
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
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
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
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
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
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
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
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    });
    
    if (!response.ok) {
      throw new HttpError(`删除平台失败: ${response.status}`, response.status);
    }
  }
};
