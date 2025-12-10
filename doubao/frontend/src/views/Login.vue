<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="card-header">
          <span>短信发送平台登录</span>
        </div>
      </template>
      <el-form :model="loginForm" ref="loginFormRef" :rules="loginRules" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名"></el-input>
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码"></el-input>
        </el-form-item>
        <el-form-item label="验证码" prop="captcha">
          <div style="display: flex; gap: 10px; align-items: center;">
            <el-input v-model="loginForm.captcha" placeholder="请输入验证码" style="flex: 1;"></el-input>
            <canvas ref="captchaCanvas" @click="refreshCaptcha" style="width: 120px; height: 40px; cursor: pointer; border-radius: 4px; border: 1px solid #dcdfe6;" width="120" height="40" title="点击刷新验证码"></canvas>
          </div>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleLogin" style="width: 100%"></el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElForm, ElFormItem, ElInput, ElButton, ElCard, ElMessage, FormRules } from 'element-plus'

const router = useRouter()
const loginFormRef = ref<InstanceType<typeof ElForm>>()

// 表单校验规则
const loginRules: FormRules = {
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

// 图文验证码相关
const captchaCode = ref('')
const captchaCanvas = ref<HTMLCanvasElement | null>(null)

// 生成随机验证码字符
const generateCaptchaCode = () => {
  const chars = 'ABCDEFGHJKMNPQRSTWXYZabcdefhijkmnprstwxyz0123456789'
  let code = ''
  for (let i = 0; i < 4; i++) {
    code += chars.charAt(Math.floor(Math.random() * chars.length))
  }
  return code
}

// 绘制验证码图片
const drawCaptcha = () => {
  if (!captchaCanvas.value) return
  
  const ctx = captchaCanvas.value.getContext('2d')
  if (!ctx) return
  
  // 清空画布
  ctx.clearRect(0, 0, captchaCanvas.value.width, captchaCanvas.value.height)
  
  // 生成验证码
  captchaCode.value = generateCaptchaCode()
  
  // 绘制背景
  ctx.fillStyle = '#f5f7fa'
  ctx.fillRect(0, 0, captchaCanvas.value.width, captchaCanvas.value.height)
  
  // 绘制干扰线
  for (let i = 0; i < 4; i++) {
    ctx.strokeStyle = `rgb(${Math.floor(Math.random() * 200)}, ${Math.floor(Math.random() * 200)}, ${Math.floor(Math.random() * 200)})`
    ctx.beginPath()
    ctx.moveTo(Math.random() * captchaCanvas.value.width, Math.random() * captchaCanvas.value.height)
    ctx.lineTo(Math.random() * captchaCanvas.value.width, Math.random() * captchaCanvas.value.height)
    ctx.stroke()
  }
  
  // 绘制噪点
  for (let i = 0; i < 30; i++) {
    ctx.fillStyle = `rgb(${Math.floor(Math.random() * 200)}, ${Math.floor(Math.random() * 200)}, ${Math.floor(Math.random() * 200)})`
    ctx.beginPath()
    ctx.arc(Math.random() * captchaCanvas.value.width, Math.random() * captchaCanvas.value.height, 1, 0, Math.PI * 2)
    ctx.fill()
  }
  
  // 绘制验证码字符
  ctx.font = '20px Arial'
  ctx.textAlign = 'center'
  
  for (let i = 0; i < captchaCode.value.length; i++) {
    const x = 20 + i * 25
    const y = captchaCanvas.value.height / 2 + 8
    
    // 随机颜色
    ctx.fillStyle = `rgb(${Math.floor(Math.random() * 100)}, ${Math.floor(Math.random() * 100)}, ${Math.floor(Math.random() * 150)})`
    
    // 随机旋转角度
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate((Math.random() - 0.5) * 0.5)
    ctx.fillText(captchaCode.value[i], 0, 0)
    ctx.restore()
  }
}

// 刷新验证码
const refreshCaptcha = () => {
  drawCaptcha()
}

// 初始化验证码
onMounted(() => {
  drawCaptcha()
})

const handleLogin = () => {
  if (!loginFormRef.value) return
  loginFormRef.value.validate((valid) => {
    if (valid) {
      // 这里应该调用后端接口进行登录验证，包括验证码校验
      // 验证码校验逻辑
      if (loginForm.captcha.toLowerCase() === captchaCode.value.toLowerCase()) {
        localStorage.setItem('token', 'fake-token')
        ElMessage.success('登录成功')
        router.push('/dashboard')
      } else {
        ElMessage.error('验证码错误，请重新输入')
        refreshCaptcha()
        loginForm.captcha = ''
      }
    } else {
      ElMessage.error('请输入完整的登录信息')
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