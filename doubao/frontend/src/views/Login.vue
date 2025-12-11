<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="card-header">
          <span>短信发送平台登录</span>
        </div>
      </template>
      <el-form :model="loginForm" :rules="rules" ref="loginFormRef" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名"></el-input>
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码"></el-input>
        </el-form-item>
        <el-form-item label="验证码" prop="captcha">
          <div style="display: flex; gap: 10px; align-items: center;">
            <el-input v-model="loginForm.captcha" placeholder="请输入验证码" style="flex: 1;"></el-input>
            <canvas ref="captchaCanvas" @click="refreshCaptcha" style="width: 120px; height: 40px; cursor: pointer; border-radius: 4px; background-color: #f5f7fa;" alt="验证码"></canvas>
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
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElForm, ElFormItem, ElInput, ElButton, ElCard, ElMessage } from 'element-plus'

const router = useRouter()
const loginFormRef = ref<InstanceType<typeof ElForm>>()

const loginForm = reactive({
  username: '',
  password: '',
  captcha: ''
})

// 表单验证规则
const rules = ref({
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
})

const captchaCode = ref('')
const captchaCanvas = ref<HTMLCanvasElement | null>(null)

// 生成随机验证码
const generateCaptcha = () => {
  const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  let code = ''
  for (let i = 0; i < 4; i++) {
    code += chars.charAt(Math.floor(Math.random() * chars.length))
  }
  return code
}

// 绘制验证码
const drawCaptcha = () => {
  if (!captchaCanvas.value) return
  const ctx = captchaCanvas.value.getContext('2d')
  if (!ctx) return
  
  // 清空画布
  ctx.clearRect(0, 0, captchaCanvas.value.width, captchaCanvas.value.height)
  
  // 设置背景色
  ctx.fillStyle = '#f5f7fa'
  ctx.fillRect(0, 0, captchaCanvas.value.width, captchaCanvas.value.height)
  
  // 生成随机验证码
  captchaCode.value = generateCaptcha()
  
  // 设置字体
  ctx.font = '20px Arial'
  ctx.textBaseline = 'middle'
  
  // 逐个绘制字符，每个字符使用不同的颜色和位置
  for (let i = 0; i < captchaCode.value.length; i++) {
    ctx.fillStyle = `rgb(${Math.floor(Math.random() * 100)}, ${Math.floor(Math.random() * 100)}, ${Math.floor(Math.random() * 100)})`
    const x = 15 + i * 25
    const y = captchaCanvas.value.height / 2 + Math.random() * 10 - 5
    ctx.fillText(captchaCode.value[i], x, y)
  }
  
  // 添加干扰线
  for (let i = 0; i < 4; i++) {
    ctx.strokeStyle = `rgb(${Math.floor(Math.random() * 150)}, ${Math.floor(Math.random() * 150)}, ${Math.floor(Math.random() * 150)})`
    ctx.beginPath()
    ctx.moveTo(Math.random() * captchaCanvas.value.width, Math.random() * captchaCanvas.value.height)
    ctx.lineTo(Math.random() * captchaCanvas.value.width, Math.random() * captchaCanvas.value.height)
    ctx.stroke()
  }
  
  // 添加干扰点
  for (let i = 0; i < 30; i++) {
    ctx.fillStyle = `rgb(${Math.floor(Math.random() * 200)}, ${Math.floor(Math.random() * 200)}, ${Math.floor(Math.random() * 200)})`
    ctx.beginPath()
    ctx.arc(Math.random() * captchaCanvas.value.width, Math.random() * captchaCanvas.value.height, 1, 0, Math.PI * 2)
    ctx.fill()
  }
}

const refreshCaptcha = () => {
  drawCaptcha()
}

// 初始化验证码
onMounted(() => {
  if (captchaCanvas.value) {
    captchaCanvas.value.width = 120
    captchaCanvas.value.height = 40
  }
  drawCaptcha()
})

const handleLogin = () => {
  if (!loginFormRef.value) return
  loginFormRef.value.validate((valid) => {
    if (valid) {
      if (!loginForm.captcha) {
        ElMessage.error('请输入验证码')
        return
      }
      // 校验验证码
      if (loginForm.captcha.toLowerCase() !== captchaCode.value.toLowerCase()) {
        ElMessage.error('验证码错误，请重新输入')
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