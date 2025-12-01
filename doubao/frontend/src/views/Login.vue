<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="card-header">
          <span>短信发送平台登录</span>
        </div>
      </template>
      <el-form :model="loginForm" :rules="loginRules" ref="loginFormRef" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名"></el-input>
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码"></el-input>
        </el-form-item>
        <el-form-item label="验证码" prop="captcha">
          <div style="display: flex; gap: 10px;">
            <el-input v-model="loginForm.captcha" placeholder="请输入验证码" style="flex: 1;"></el-input>
            <img :src="captcha.imageSrc" alt="验证码" style="cursor: pointer;" @click="refreshCaptcha">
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
import generateCaptcha from '../utils/captcha'
import { userApi } from '../utils/api'

const router = useRouter()
const loginFormRef = ref<InstanceType<typeof ElForm>>()

const captcha = reactive({
  text: '',
  imageSrc: ''
})

// 生成初始验证码
const generateInitialCaptcha = () => {
  const result = generateCaptcha()
  captcha.text = result.text
  captcha.imageSrc = result.imageSrc
}

// 页面加载时生成初始验证码
generateInitialCaptcha()

const loginRules = reactive({
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' }
  ],
  captcha: [
    { required: true, message: '请输入验证码', trigger: 'blur' },
    { validator: (_rule: any, value: string, callback: any) => {
      if (value.toLowerCase() !== captcha.text.toLowerCase()) {
        callback(new Error('验证码不正确'))
      } else {
        callback()
      }
    }, trigger: 'blur' }
  ]
})

const loginForm = reactive({
  username: '',
  password: '',
  captcha: ''
})

const handleLogin = async () => {
  if (!loginFormRef.value) return
  loginFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        // 调用后端登录接口
        const response = await userApi.login({
          username: loginForm.username,
          password: loginForm.password
        })
        
        // 保存令牌到本地存储
        localStorage.setItem('token', response.access_token)
        
        ElMessage.success('登录成功')
        router.push('/dashboard')
      } catch (error) {
        ElMessage.error('登录失败：用户名或密码错误')
        console.error('登录错误：', error)
      }
    } else {
      ElMessage.error('请输入正确的用户名和密码')
    }
  })
}

const refreshCaptcha = () => {
  const result = generateCaptcha()
  captcha.text = result.text
  captcha.imageSrc = result.imageSrc
  // 如果需要清除输入框
  loginForm.captcha = ''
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