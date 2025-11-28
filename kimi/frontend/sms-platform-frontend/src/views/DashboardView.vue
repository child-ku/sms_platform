<template>
  <div class="dashboard-container">
    <el-container>
      <!-- 头部 -->
      <el-header class="dashboard-header">
        <div class="header-left">
          <h2>短信发送平台管理系统</h2>
        </div>
        <div class="header-right">
          <span class="username">欢迎，{{ username }}</span>
          <el-button type="danger" size="small" @click="handleLogout">
            退出登录
          </el-button>
        </div>
      </el-header>
      
      <el-container>
        <!-- 侧边栏 -->
        <el-aside width="200px" class="dashboard-aside">
          <el-menu
            :default-active="$route.path"
            router
            background-color="#304156"
            text-color="#bfcbd9"
            active-text-color="#409EFF"
          >
            <el-menu-item index="/dashboard/sms-platforms">
              <el-icon><Platform /></el-icon>
              <span>短信平台维护</span>
            </el-menu-item>
            
            <el-menu-item index="/dashboard/sms-templates">
              <el-icon><Document /></el-icon>
              <span>短信模板维护</span>
            </el-menu-item>
            
            <el-menu-item index="/dashboard/sms-statistics">
              <el-icon><TrendCharts /></el-icon>
              <span>短信发送统计</span>
            </el-menu-item>
            
            <el-menu-item index="/dashboard/operation-logs">
              <el-icon><Clock /></el-icon>
              <span>操作日志查看</span>
            </el-menu-item>
            
            <el-sub-menu index="system-management">
              <template #title>
                <el-icon><Setting /></el-icon>
                <span>系统管理</span>
              </template>
              <el-menu-item index="/dashboard/role-management">
                <el-icon><UserFilled /></el-icon>
                <span>角色管理</span>
              </el-menu-item>
              <el-menu-item index="/dashboard/menu-management">
                <el-icon><Menu /></el-icon>
                <span>菜单管理</span>
              </el-menu-item>
              <el-menu-item index="/dashboard/role-menu-management">
                <el-icon><Connection /></el-icon>
                <span>角色菜单关系</span>
              </el-menu-item>
              <el-menu-item index="/dashboard/role-user-management">
                <el-icon><User /></el-icon>
                <span>角色用户关系</span>
              </el-menu-item>
              <el-menu-item index="/dashboard/user-management">
                <el-icon><Avatar /></el-icon>
                <span>用户管理</span>
              </el-menu-item>
            </el-sub-menu>
          </el-menu>
        </el-aside>
        
        <!-- 主内容区 -->
        <el-main class="dashboard-main">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Avatar, TrendCharts } from '@element-plus/icons-vue'

const router = useRouter()
const username = ref('')

onMounted(() => {
  username.value = localStorage.getItem('username') || '管理员'
})

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('username')
  ElMessage.success('已退出登录')
  router.push('/')
}
</script>

<style scoped>
.dashboard-container {
  width: 100vw;
  height: 100vh;
  margin: 0;
  padding: 0;
}

.dashboard-header {
  background-color: #304156;
  color: white;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  width: 100%;
}

.header-left h2 {
  margin: 0;
  font-size: 20px;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 15px;
}

.username {
  font-size: 14px;
}

.dashboard-aside {
  background-color: #304156;
  height: calc(100vh - 60px);
}

.dashboard-main {
  background-color: #f5f5f5;
  padding: 20px;
  height: calc(100vh - 60px);
  overflow-y: auto;
  width: 100%;
}
</style>