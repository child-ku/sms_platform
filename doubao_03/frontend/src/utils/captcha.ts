// 生成随机验证码
interface CaptchaResult {
  text: string;
  imageSrc: string;
}

// 随机字符集（排除容易混淆的字符）
const charset = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';

// 生成随机颜色
function getRandomColor(min: number, max: number): string {
  const r = Math.floor(Math.random() * (max - min + 1)) + min;
  const g = Math.floor(Math.random() * (max - min + 1)) + min;
  const b = Math.floor(Math.random() * (max - min + 1)) + min;
  return `rgb(${r}, ${g}, ${b})`;
}

// 生成验证码
function generateCaptcha(width = 100, height = 40, length = 4): CaptchaResult {
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d');
  if (!ctx) throw new Error('Failed to get canvas context');

  // 绘制背景
  ctx.fillStyle = getRandomColor(200, 250);
  ctx.fillRect(0, 0, width, height);

  // 绘制干扰线
  for (let i = 0; i < 6; i++) {
    ctx.strokeStyle = getRandomColor(100, 200);
    ctx.beginPath();
    ctx.moveTo(Math.random() * width, Math.random() * height);
    ctx.lineTo(Math.random() * width, Math.random() * height);
    ctx.stroke();
  }

  // 绘制验证码字符
  let captchaText = '';
  const fontSize = height * 0.7;
  ctx.font = `${fontSize}px Arial`;
  ctx.textBaseline = 'middle';

  for (let i = 0; i < length; i++) {
    const char = charset[Math.floor(Math.random() * charset.length)];
    captchaText += char;
    ctx.fillStyle = getRandomColor(50, 150);
    ctx.save();
    // 计算字符位置，确保字符在canvas内
    const x = (i + 1) * width / (length + 1);
    ctx.translate(x, height / 2);
    ctx.rotate(Math.random() * 0.4 - 0.2); // 随机旋转
    // 绘制字符，确保不超出边界
    ctx.fillText(char, -fontSize / 4, 0);
    ctx.restore();
  }

  // 绘制干扰点
  for (let i = 0; i < 20; i++) {
    ctx.fillStyle = getRandomColor(150, 200);
    ctx.beginPath();
    ctx.arc(Math.random() * width, Math.random() * height, 1, 0, Math.PI * 2);
    ctx.fill();
  }

  return {
    text: captchaText,
    imageSrc: canvas.toDataURL('image/png')
  };
}

export default generateCaptcha;