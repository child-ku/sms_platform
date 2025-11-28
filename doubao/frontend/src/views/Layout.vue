<template>
  <el-container style="height: 100vh; width: 100%;">
    <el-aside width="200px" style="background-color: #304156">
      <el-menu
        default-active=""
        class="el-menu-vertical-demo"
        background-color="#304156"
        text-color="#fff"
        active-text-color="#409eff"
        router
      >
        <el-menu-item index="/dashboard">
          <el-icon><House /></el-icon>
          <span>首页</span>
        </el-menu-item>
        <el-sub-menu index="sms">
          <template #title>
            <el-icon><Message /></el-icon>
            <span>短信管理</span>
          </template>
          <el-menu-item index="/dashboard/sms-platform">短信平台维护</el-menu-item>
          <el-menu-item index="/dashboard/sms-template">短信模板维护</el-menu-item>
          <el-menu-item index="/dashboard/sms-application">短信应用管理</el-menu-item>
          <el-menu-item index="/dashboard/sms-stats">短信应用统计</el-menu-item>
        </el-sub-menu>
        <el-menu-item index="/dashboard/operation-log">
          <el-icon><Clock /></el-icon>
          <span>操作日志</span>
        </el-menu-item>
        <el-sub-menu index="system">
          <template #title>
            <el-icon><Setting /></el-icon>
            <span>系统管理</span>
          </template>
          <el-menu-item index="/dashboard/role-management">
            <el-icon><User /></el-icon>
            <span>角色管理</span>
          </el-menu-item>
          <el-menu-item index="/dashboard/menu-management">
            <el-icon><Menu /></el-icon>
            <span>菜单管理</span>
          </el-menu-item>
          <el-menu-item index="/dashboard/user-management">
            <el-icon><User /></el-icon>
            <span>用户管理</span>
          </el-menu-item>
        </el-sub-menu>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header style="background-color: #fff; box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);">
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <h1 style="margin: 0; font-size: 18px; color: #333;">短信发送平台</h1>
          <el-button type="text" @click="handleLogout">退出登录</el-button>
        </div>
      </el-header>
      <el-main style="padding: 20px; width: 100%;">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import { ElContainer, ElAside, ElMenu, ElSubMenu, ElMenuItem, ElHeader, ElMain, ElButton, ElMessage } from 'element-plus'
import { House, Message, Clock, Setting, User, Menu } from '@element-plus/icons-vue'

const router = useRouter()

const handleLogout = () => {
  localStorage.removeItem('token')
  ElMessage.success('退出登录成功')
  router.push('/login')
}
</script>

<style scoped>
.el-menu {
  border-right: none;
}

.el-header {
  padding: 0 20px;
}
</style>