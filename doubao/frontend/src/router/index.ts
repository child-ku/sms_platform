import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Layout from '../views/Layout.vue'
import Dashboard from '../views/Dashboard.vue'
import SmsPlatform from '../views/SmsPlatform.vue'
import SmsTemplate from '../views/SmsTemplate.vue'
import OperationLog from '../views/OperationLog.vue'
import RoleManagement from '../views/RoleManagement.vue'
import MenuManagement from '../views/MenuManagement.vue'
import UserManagement from '../views/UserManagement.vue'
import SmsApplication from '../views/SmsApplication.vue'
import SmsStats from '../views/SmsStats.vue'

const routes = [
  { path: '/', component: Login },
  { path: '/test-platform', component: SmsPlatform }, // 用于测试的直接访问路由
  {
    path: '/dashboard',
    component: Layout,
    children: [
      { path: '', component: Dashboard },
      { path: 'sms-platform', component: SmsPlatform },
      { path: 'sms-template', component: SmsTemplate },
      { path: 'sms-application', component: SmsApplication },
      { path: 'sms-stats', component: SmsStats },
      { path: 'operation-log', component: OperationLog },
      { path: 'role-management', component: RoleManagement },
      { path: 'menu-management', component: MenuManagement },
      { path: 'user-management', component: UserManagement }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router