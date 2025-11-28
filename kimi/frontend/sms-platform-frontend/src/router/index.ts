import { createRouter, createWebHistory } from 'vue-router'
import LoginView from '../views/LoginView.vue'
import { ElMessage } from 'element-plus'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'login',
      component: LoginView,
    },
    {
      path: '/dashboard',
      name: 'dashboard',
      component: () => import('../views/DashboardView.vue'),
      children: [
        {
          path: 'sms-platforms',
          name: 'sms-platforms',
          component: () => import('../views/SmsPlatformView.vue')
        },
        {
          path: 'sms-templates',
          name: 'sms-templates',
          component: () => import('../views/SmsTemplateView.vue')
        },
        {
          path: 'operation-logs',
          name: 'operation-logs',
          component: () => import('../views/OperationLogView.vue')
        },
        {
          path: 'role-management',
          name: 'role-management',
          component: () => import('../views/RoleManagementView.vue')
        },
        {
          path: 'menu-management',
          name: 'menu-management',
          component: () => import('../views/MenuManagementView.vue')
        },
        {
          path: 'role-menu-management',
          name: 'role-menu-management',
          component: () => import('../views/RoleMenuManagementView.vue')
        },
        {
          path: 'role-user-management',
          name: 'role-user-management',
          component: () => import('../views/RoleUserManagementView.vue')
        },
        {
          path: 'user-management',
          name: 'user-management',
          component: () => import('../views/UserManagementView.vue')
        },
        {
          path: 'sms-statistics',
          name: 'sms-statistics',
          component: () => import('../views/SmsStatisticsView.vue')
        }
      ]
    },
  ],
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  
  if (to.path === '/') {
    // 如果是登录页
    if (token) {
      // 已登录，跳转到首页
      next('/dashboard/sms-platforms')
    } else {
      // 未登录，继续访问登录页
      next()
    }
  } else {
    // 如果是其他页面
    if (token) {
      // 已登录，继续访问
      next()
    } else {
      // 未登录，跳转到登录页
      ElMessage.warning('请先登录')
      next('/')
    }
  }
})

export default router
