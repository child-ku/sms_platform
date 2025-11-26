// 角色相关类型定义
export interface Role {
  id: number
  name: string
  code: string
  description: string
  status: number // 0:禁用, 1:启用
  createTime: string
  updateTime: string
}

export interface RoleForm {
  id?: number
  name: string
  code: string
  description: string
  status: number
}

// 菜单相关类型定义
export interface Menu {
  id: number
  parentId: number | null
  name: string
  icon: string
  type: number // 0:目录, 1:菜单, 2:按钮
  path: string
  component: string
  permission: string
  sort: number
  status: number // 0:禁用, 1:启用
  children?: Menu[]
}

export interface MenuForm {
  id?: number
  parentId: number | null
  name: string
  icon: string
  type: number
  path: string
  component: string
  permission: string
  sort: number
  status: number
}

// 用户相关类型定义
export interface User {
  id: number
  username: string
  realName: string
  email: string
  phone: string
  status: number // 0:禁用, 1:启用
  createTime: string
  updateTime?: string
}

export interface UserForm {
  id?: number
  username: string
  realName: string
  email: string
  phone: string
  status: number
  password?: string
}

// 角色菜单关系类型定义
export interface RoleMenuRelation {
  roleId: number
  menuId: number
}

export interface RoleMenuPermission {
  roleId: number
  menuIds: number[]
}

// 角色用户关系类型定义
export interface RoleUserRelation {
  roleId: number
  userId: number
}

export interface RoleUserAssignment {
  roleId: number
  userIds: number[]
}

// 分页相关类型定义
export interface PaginationParams {
  current: number
  pageSize: number
  total?: number
}

export interface PaginatedResponse<T> {
  data: T[]
  pagination: {
    current: number
    pageSize: number
    total: number
    pages: number
  }
}

// 搜索条件类型定义
export interface RoleSearchParams {
  name?: string
  code?: string
  status?: number
}

export interface MenuSearchParams {
  name?: string
  type?: number
  status?: number
}

export interface UserSearchParams {
  username?: string
  realName?: string
  email?: string
  status?: number
}

// API响应类型定义
export interface ApiResponse<T> {
  code: number
  message: string
  data: T
  success: boolean
}

export interface ApiError {
  code: number
  message: string
  details?: any
}

// 枚举定义
export enum MenuType {
  DIRECTORY = 0,
  MENU = 1,
  BUTTON = 2
}

export enum Status {
  DISABLED = 0,
  ENABLED = 1
}

export enum RoleCode {
  SUPER_ADMIN = 'SUPER_ADMIN',
  ADMIN = 'ADMIN',
  USER = 'USER'
}