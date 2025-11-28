<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="login-header">
          <h2>短信发送平台登录</h2>
        </div>
      </template>
      
      <el-form
        ref="loginFormRef"
        :model="loginForm"
        :rules="loginRules"
        label-width="80px"
        class="login-form"
      >
        <el-form-item label="用户名" prop="username">
          <el-input
            v-model="loginForm.username"
            placeholder="请输入用户名"
            prefix-icon="User"
          />
        </el-form-item>
        
        <el-form-item label="密码" prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            placeholder="请输入密码"
            prefix-icon="Lock"
            show-password
          />
        </el-form-item>
        
        <el-form-item label="验证码" prop="captcha">
          <div class="captcha-input-container">
            <el-input
              v-model="loginForm.captcha"
              placeholder="请输入验证码"
              prefix-icon="Key"
              class="captcha-input"
              @keyup.enter="handleLogin"
            />
            <Captcha ref="captchaRef" @captcha-generated="handleCaptchaGenerated" />
          </div>
        </el-form-item>
        
        <el-form-item>
          <el-button
            type="primary"
            @click="handleLogin"
            :loading="loading"
            class="login-button"
          >
            登录
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import type { FormInstance, FormRules } from 'element-plus'
import Captcha from '@/components/Captcha.vue'
import { useUserStore } from '@/stores/user'
import type { LoginRequest } from '@/api/user'

const router = useRouter()
const userStore = useUserStore()
const loginFormRef = ref<FormInstance>()
const captchaRef = ref<InstanceType<typeof Captcha>>()
const loading = ref(false)

const loginForm = reactive({
  username: '',
  password: '',
  captcha: '',
  captchaId: ''
})

const loginRules: FormRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码长度至少6位', trigger: 'blur' }
  ],
  captcha: [
    { required: true, message: '请输入验证码', trigger: 'blur' },
    { len: 4, message: '验证码长度为4位', trigger: 'blur' }
  ]
}

// 处理验证码生成
const handleCaptchaGenerated = (captcha: string) => {
  loginForm.captchaId = captcha
}

const handleLogin = async () => {
  if (!loginFormRef.value) return
  
  await loginFormRef.value.validate(async (valid) => {
    if (valid) {
      loading.value = true
      
      try {
        // 验证验证码
        console.log('captchaRef.value:', captchaRef.value)
        
        if (!captchaRef.value?.validateCaptcha(loginForm.captcha)) {
          ElMessage.error('验证码错误！')
          captchaRef.value?.generateCaptcha()
          loginForm.captcha = ''
          loading.value = false
          return
        }

        // 执行登录
        const loginRequest: LoginRequest = {
          username: loginForm.username,
          password: loginForm.password,
          captcha: loginForm.captcha,
          captchaId: loginForm.captchaId
        }

        const result = await userStore.login(loginRequest)
        
        if (result.success) {
          router.push('/dashboard/sms-platforms')
        } else {
          // 登录失败，刷新验证码
          captchaRef.value?.generateCaptcha()
          loginForm.captcha = ''
        }
      } catch (error) {
        console.error('Login error:', error)
        ElMessage.error('登录失败，请重试！')
        captchaRef.value?.generateCaptcha()
        loginForm.captcha = ''
      } finally {
        loading.value = false
      }
    }
  })
}
</script>

<style scoped>
.login-container {
  width: 100vw;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  margin: 0;
  padding: 0;
}

.login-card {
  width: 400px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

.login-header {
  text-align: center;
  color: #333;
}

.login-form {
  padding: 20px 0;
}

.login-button {
  width: 100%;
}

.captcha-input-container {
  display: flex;
  align-items: center;
  gap: 10px;
}

.captcha-input {
  flex: 1;
}
</style>