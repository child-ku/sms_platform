<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="card-header">
          <span>短信发送平台登录</span>
        </div>
      </template>
      <el-form :model="loginForm" ref="loginFormRef" :rules="rules" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名"></el-input>
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码"></el-input>
        </el-form-item>
        <el-form-item label="验证码" prop="captcha">
          <div style="display: flex; gap: 10px; align-items: center;">
            <el-input v-model="loginForm.captcha" placeholder="请输入验证码" style="flex: 1;"></el-input>
            <div class="captcha-img" @click="refreshCaptcha" style="width: 120px; height: 40px; border: 1px solid #dcdfe6; border-radius: 4px; cursor: pointer; display: flex; align-items: center; justify-content: center; background: #f5f7fa;">
              <span v-html="captchaCode"></span>
            </div>
          </div>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleLogin" style="width: 100%">登录</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElForm, ElFormItem, ElInput, ElButton, ElCard, ElMessage } from 'element-plus'

const router = useRouter()
const loginFormRef = ref<InstanceType<typeof ElForm>>()

// 表单验证规则
const rules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' }
  ],
  captcha: [
    { required: true, message: '请输入验证码', trigger: 'blur' },
    { min: 4, max: 4, message: '验证码长度为4位', trigger: 'blur' }
  ]
}

const loginForm = reactive({
  username: '',
  password: '',
  captcha: ''
})

const captchaCode = ref('')
const captchaAnswer = ref('')

// 生成随机验证码
const generateCaptcha = () => {
  const chars = 'ABCDEFGHJKMNPQRSTWXYZabcdefhijkmnprstwxyz0123456789'
  let code = ''
  for (let i = 0; i < 4; i++) {
    code += chars.charAt(Math.floor(Math.random() * chars.length))
  }
  captchaAnswer.value = code
  // 添加干扰效果
  let html = ''
  code.split('').forEach((char, index) => {
    const rotate = (Math.random() - 0.5) * 60
    const fontSize = 16 + Math.random() * 8
    html += `<span style="display: inline-block; transform: rotate(${rotate}deg); font-size: ${fontSize}px; color: rgb(${Math.floor(Math.random() * 100)}, ${Math.floor(Math.random() * 100)}, ${Math.floor(Math.random() * 100)}); margin: 0 2px;">${char}</span>`
  })
  captchaCode.value = html
}

// 刷新验证码
const refreshCaptcha = () => {
  generateCaptcha()
}

// 页面加载时生成验证码
generateCaptcha()

const handleLogin = () => {
  if (!loginFormRef.value) return
  loginFormRef.value.validate((valid) => {
    if (valid) {
      // 验证验证码
      if (loginForm.captcha.toLowerCase() !== captchaAnswer.value.toLowerCase()) {
        ElMessage.error('验证码输入错误')
        refreshCaptcha()
        loginForm.captcha = ''
        return
      }
      // 这里应该调用后端接口进行登录验证
      // 暂时模拟登录成功
      localStorage.setItem('token', 'fake-token')
      ElMessage.success('登录成功')
      router.push('/dashboard')
    } else {
      ElMessage.error('请输入正确的用户名和密码')
    }
  })
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f7fa;
}

.login-card {
  width: 400px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.card-header {
  text-align: center;
  font-size: 18px;
  font-weight: bold;
}
</style>