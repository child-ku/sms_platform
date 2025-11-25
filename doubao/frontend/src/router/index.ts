import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Layout from '../views/Layout.vue'
import Dashboard from '../views/Dashboard.vue'
import SmsPlatform from '../views/SmsPlatform.vue'
import SmsTemplate from '../views/SmsTemplate.vue'
import OperationLog from '../views/OperationLog.vue'

const routes = [
  { path: '/', component: Login },
  {
    path: '/dashboard',
    component: Layout,
    children: [
      { path: '', component: Dashboard },
      { path: 'sms-platform', component: SmsPlatform },
      { path: 'sms-template', component: SmsTemplate },
      { path: 'operation-log', component: OperationLog }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router