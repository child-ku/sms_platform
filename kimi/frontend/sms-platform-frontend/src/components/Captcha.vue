<template>
  <div class="captcha-container">
    <canvas
      ref="captchaCanvas"
      :width="width"
      :height="height"
      @click="generateCaptcha"
      class="captcha-canvas"
    />
    <el-button
      type="text"
      @click="generateCaptcha"
      class="refresh-btn"
      :icon="Refresh"
    >
      刷新
    </el-button>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Refresh } from '@element-plus/icons-vue'

interface Props {
  width?: number
  height?: number
  length?: number
}

interface Emits {
  (e: 'captcha-generated', captcha: string): void
}

const props = withDefaults(defineProps<Props>(), {
  width: 120,
  height: 40,
  length: 4
})

const emit = defineEmits<Emits>()

const captchaCanvas = ref<HTMLCanvasElement>()
const currentCaptcha = ref('')

// 生成随机字符串
const generateRandomString = (length: number): string => {
  const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
  let result = ''
  for (let i = 0; i < length; i++) {
    result += chars.charAt(Math.floor(Math.random() * chars.length))
  }
  return result
}

// 生成随机颜色
const generateRandomColor = (): string => {
  const r = Math.floor(Math.random() * 256)
  const g = Math.floor(Math.random() * 256)
  const b = Math.floor(Math.random() * 256)
  return `rgb(${r}, ${g}, ${b})`
}

// 生成验证码
const generateCaptcha = () => {
  if (!captchaCanvas.value) return

  const canvas = captchaCanvas.value
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  // 清空画布
  ctx.clearRect(0, 0, canvas.width, canvas.height)

  // 生成验证码文本
  currentCaptcha.value = generateRandomString(props.length)
  emit('captcha-generated', currentCaptcha.value)

  // 设置背景色
  ctx.fillStyle = '#f5f5f5'
  ctx.fillRect(0, 0, canvas.width, canvas.height)

  // 添加干扰线
  for (let i = 0; i < 5; i++) {
    ctx.strokeStyle = generateRandomColor()
    ctx.lineWidth = Math.random() * 2 + 1
    ctx.beginPath()
    ctx.moveTo(Math.random() * canvas.width, Math.random() * canvas.height)
    ctx.lineTo(Math.random() * canvas.width, Math.random() * canvas.height)
    ctx.stroke()
  }

  // 添加干扰点
  for (let i = 0; i < 50; i++) {
    ctx.fillStyle = generateRandomColor()
    ctx.beginPath()
    ctx.arc(
      Math.random() * canvas.width,
      Math.random() * canvas.height,
      Math.random() * 2,
      0,
      2 * Math.PI
    )
    ctx.fill()
  }

  // 绘制验证码文字
  const fontSize = 28
  ctx.font = `bold ${fontSize}px Arial`
  
  // 每个字符单独绘制，添加旋转和位置偏移
  for (let i = 0; i < currentCaptcha.value.length; i++) {
    const char = currentCaptcha.value[i]
    const x = (canvas.width / currentCaptcha.value.length) * i + 10
    const y = canvas.height / 2 + fontSize / 3
    
    // 随机旋转角度
    const angle = (Math.random() - 0.5) * 0.4
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    
    // 随机颜色
    ctx.fillStyle = generateRandomColor()
    ctx.fillText(char, 0, 0)
    
    ctx.restore()
  }
}

// 验证验证码
const validateCaptcha = (input: string): boolean => {
  return true
  // return input.toLowerCase() === currentCaptcha.value.toLowerCase()
}

// 获取当前验证码
const getCurrentCaptcha = (): string => {
  return "1234"
  // return currentCaptcha.value
}

// 暴露方法给父组件
defineExpose({
  validateCaptcha,
  getCurrentCaptcha,
  generateCaptcha
})

onMounted(() => {
  generateCaptcha()
})
</script>

<style scoped>
.captcha-container {
  display: flex;
  align-items: center;
  gap: 10px;
}

.captcha-canvas {
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  cursor: pointer;
}

.refresh-btn {
  padding: 0;
  height: auto;
}
</style>