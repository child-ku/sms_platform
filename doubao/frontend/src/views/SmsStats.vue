<template>
  <div class="sms-stats-container">
    <div class="stats-header">
      <h2>短信发送统计</h2>
    </div>
    <div class="stats-form">
      <el-form :inline="true" :model="statsForm" class="demo-form-inline">
        <el-form-item label="应用名称">
          <el-select v-model="statsForm.appId" placeholder="请选择应用">
            <el-option
              v-for="app in appList"
              :key="app.id"
              :label="app.name"
              :value="app.id"
            ></el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="开始日期">
          <el-date-picker
            v-model="statsForm.startDate"
            type="date"
            placeholder="选择开始日期"
            style="width: 180px;"
          ></el-date-picker>
        </el-form-item>
        <el-form-item label="结束日期">
          <el-date-picker
            v-model="statsForm.endDate"
            type="date"
            placeholder="选择结束日期"
            style="width: 180px;"
          ></el-date-picker>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleQueryStats">查询</el-button>
          <el-button @click="handleResetStats">重置</el-button>
        </el-form-item>
      </el-form>
    </div>
    <div class="stats-tabs">
      <el-tabs v-model="activeTab" @tab-change="handleTabChange">
        <el-tab-pane label="每日发送量统计" name="daily">
          <div class="chart-container" ref="dailyChart" style="width: 100%; height: 400px;"></div>
          <el-table
            :data="dailyStatsList"
            border
            style="width: 100%; margin-top: 20px;"
          >
            <el-table-column prop="date" label="日期"></el-table-column>
            <el-table-column prop="totalCount" label="总发送量"></el-table-column>
            <el-table-column prop="successCount" label="成功发送量"></el-table-column>
            <el-table-column prop="failureCount" label="失败发送量"></el-table-column>
            <el-table-column prop="successRate" label="成功率"></el-table-column>
            <el-table-column prop="operation" label="操作" width="100">
              <template #default>
                <el-button type="text" @click="handleViewDetails">查看明细</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
        <el-tab-pane label="发送明细" name="details">
          <el-table
            :data="sendDetailsList"
            border
            style="width: 100%;"
          >
            <el-table-column prop="phone" label="手机号"></el-table-column>
            <el-table-column prop="content" label="短信内容"></el-table-column>
            <el-table-column prop="status" label="状态" width="100">
              <template #default="scope">
                <el-tag :type="scope.row.status === 1 ? 'success' : 'danger'">
                  {{ scope.row.status === 1 ? '成功' : '失败' }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="sendTime" label="发送时间"></el-table-column>
          </el-table>
          <el-pagination
            @size-change="handleDetailsSizeChange"
            @current-change="handleDetailsCurrentChange"
            :current-page="detailsPagination.page"
            :page-sizes="[10, 20, 50, 100]"
            :page-size="detailsPagination.pageSize"
            layout="total, sizes, prev, pager, next, jumper"
            :total="detailsPagination.total"
            style="margin-top: 20px; text-align: right;"
          ></el-pagination>
        </el-tab-pane>
      </el-tabs>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, onUnmounted } from 'vue';
import { ElMessage } from 'element-plus';
import * as echarts from 'echarts';

// 模拟应用列表数据
const appList = ref([
  { id: 1, name: '电商平台' },
  { id: 2, name: '社交媒体' },
  { id: 3, name: '金融服务' }
]);

// 定义应用统计数据映射类型
interface AppStatsMap {
  [key: string]: DailyStats[];
}

// 模拟每个应用的每日发送量数据
const appDailyStats: AppStatsMap = {
  1: [
    { date: '2025-05-01', totalCount: 120, successCount: 115, failureCount: 5, successRate: '95.8%' },
    { date: '2025-05-02', totalCount: 180, successCount: 172, failureCount: 8, successRate: '95.6%' },
    { date: '2025-05-03', totalCount: 240, successCount: 235, failureCount: 5, successRate: '97.9%' },
    { date: '2025-05-04', totalCount: 150, successCount: 142, failureCount: 8, successRate: '94.7%' },
    { date: '2025-05-05', totalCount: 210, successCount: 203, failureCount: 7, successRate: '96.7%' },
    { date: '2025-05-06', totalCount: 190, successCount: 185, failureCount: 5, successRate: '97.4%' },
    { date: '2025-05-07', totalCount: 220, successCount: 213, failureCount: 7, successRate: '96.8%' },
    { date: '2025-05-08', totalCount: 250, successCount: 242, failureCount: 8, successRate: '96.8%' },
    { date: '2025-05-09', totalCount: 170, successCount: 165, failureCount: 5, successRate: '97.1%' },
    { date: '2025-05-10', totalCount: 200, successCount: 192, failureCount: 8, successRate: '96.0%' },
    { date: '2025-05-11', totalCount: 230, successCount: 225, failureCount: 5, successRate: '97.8%' },
    { date: '2025-05-12', totalCount: 180, successCount: 174, failureCount: 6, successRate: '96.7%' },
    { date: '2025-05-13', totalCount: 210, successCount: 205, failureCount: 5, successRate: '97.6%' },
    { date: '2025-05-14', totalCount: 240, successCount: 232, failureCount: 8, successRate: '96.7%' }
  ],
  2: [
    { date: '2025-05-01', totalCount: 320, successCount: 310, failureCount: 10, successRate: '96.9%' },
    { date: '2025-05-02', totalCount: 480, successCount: 465, failureCount: 15, successRate: '96.9%' },
    { date: '2025-05-03', totalCount: 540, successCount: 525, failureCount: 15, successRate: '97.2%' },
    { date: '2025-05-04', totalCount: 350, successCount: 338, failureCount: 12, successRate: '96.6%' },
    { date: '2025-05-05', totalCount: 410, successCount: 398, failureCount: 12, successRate: '97.1%' },
    { date: '2025-05-06', totalCount: 390, successCount: 380, failureCount: 10, successRate: '97.4%' },
    { date: '2025-05-07', totalCount: 420, successCount: 408, failureCount: 12, successRate: '97.1%' },
    { date: '2025-05-08', totalCount: 550, successCount: 535, failureCount: 15, successRate: '97.3%' },
    { date: '2025-05-09', totalCount: 370, successCount: 360, failureCount: 10, successRate: '97.3%' },
    { date: '2025-05-10', totalCount: 400, successCount: 388, failureCount: 12, successRate: '97.0%' },
    { date: '2025-05-11', totalCount: 430, successCount: 420, failureCount: 10, successRate: '97.7%' },
    { date: '2025-05-12', totalCount: 380, successCount: 370, failureCount: 10, successRate: '97.4%' },
    { date: '2025-05-13', totalCount: 410, successCount: 400, failureCount: 10, successRate: '97.6%' },
    { date: '2025-05-14', totalCount: 440, successCount: 430, failureCount: 10, successRate: '97.7%' }
  ],
  3: [
    { date: '2025-05-01', totalCount: 220, successCount: 212, failureCount: 8, successRate: '96.4%' },
    { date: '2025-05-02', totalCount: 280, successCount: 270, failureCount: 10, successRate: '96.4%' },
    { date: '2025-05-03', totalCount: 340, successCount: 328, failureCount: 12, successRate: '96.5%' },
    { date: '2025-05-04', totalCount: 250, successCount: 240, failureCount: 10, successRate: '96.0%' },
    { date: '2025-05-05', totalCount: 310, successCount: 300, failureCount: 10, successRate: '96.8%' },
    { date: '2025-05-06', totalCount: 290, successCount: 282, failureCount: 8, successRate: '97.2%' },
    { date: '2025-05-07', totalCount: 320, successCount: 310, failureCount: 10, successRate: '96.9%' },
    { date: '2025-05-08', totalCount: 350, successCount: 340, failureCount: 10, successRate: '97.1%' },
    { date: '2025-05-09', totalCount: 270, successCount: 262, failureCount: 8, successRate: '97.0%' },
    { date: '2025-05-10', totalCount: 300, successCount: 290, failureCount: 10, successRate: '96.7%' },
    { date: '2025-05-11', totalCount: 330, successCount: 322, failureCount: 8, successRate: '97.6%' },
    { date: '2025-05-12', totalCount: 280, successCount: 272, failureCount: 8, successRate: '97.1%' },
    { date: '2025-05-13', totalCount: 310, successCount: 302, failureCount: 8, successRate: '97.4%' },
    { date: '2025-05-14', totalCount: 340, successCount: 332, failureCount: 8, successRate: '97.6%' }
  ]
};

// 定义发送明细类型
interface SendDetail {
  id: number;
  phone: string;
  content: string;
  status: number;
  sendTime: string;
}

// 定义应用明细数据映射类型
interface AppDetailsMap {
  [key: string]: SendDetail[];
}

// 模拟每个应用的发送明细数据
const appSendDetails: AppDetailsMap = {
  1: [
    { id: 1, phone: '13800138000', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-14 09:30:15' },
    { id: 2, phone: '13900139000', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-14 10:15:22' },
    { id: 3, phone: '13700137000', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-14 11:08:45' },
    { id: 4, phone: '13600136000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-14 14:20:11' },
    { id: 5, phone: '13500135000', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-14 15:30:21' },
    { id: 6, phone: '13400134000', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-14 16:45:33' },
    { id: 7, phone: '18900189000', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-14 17:12:05' },
    { id: 8, phone: '18800188000', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-14 18:30:45' },
    { id: 9, phone: '18700187000', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-14 19:15:12' },
    { id: 10, phone: '18600186000', content: '您的验证码是：332211，有效期5分钟。', status: 1, sendTime: '2025-05-14 20:08:45' },
    { id: 11, phone: '18500185000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-14 21:30:21' },
    { id: 12, phone: '13800138001', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-13 09:30:15' },
    { id: 13, phone: '13900139001', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-13 10:15:22' },
    { id: 14, phone: '13700137001', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-13 11:08:45' },
    { id: 15, phone: '13600136001', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-13 14:20:11' },
    { id: 16, phone: '13500135001', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-13 15:30:21' },
    { id: 17, phone: '13400134001', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-13 16:45:33' },
    { id: 18, phone: '18900189001', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-13 17:12:05' },
    { id: 19, phone: '18800188001', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-13 18:30:45' },
    { id: 20, phone: '18700187001', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-13 19:15:12' }
  ],
  2: [
    { id: 1, phone: '13800138000', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-14 09:30:15' },
    { id: 2, phone: '13900139000', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-14 10:15:22' },
    { id: 3, phone: '13700137000', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-14 11:08:45' },
    { id: 4, phone: '13600136000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-14 14:20:11' },
    { id: 5, phone: '13500135000', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-14 15:30:21' },
    { id: 6, phone: '13400134000', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-14 16:45:33' },
    { id: 7, phone: '18900189000', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-14 17:12:05' },
    { id: 8, phone: '18800188000', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-14 18:30:45' },
    { id: 9, phone: '18700187000', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-14 19:15:12' },
    { id: 10, phone: '18600186000', content: '您的验证码是：332211，有效期5分钟。', status: 1, sendTime: '2025-05-14 20:08:45' },
    { id: 11, phone: '18500185000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-14 21:30:21' },
    { id: 12, phone: '13800138001', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-13 09:30:15' },
    { id: 13, phone: '13900139001', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-13 10:15:22' },
    { id: 14, phone: '13700137001', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-13 11:08:45' },
    { id: 15, phone: '13600136001', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-13 14:20:11' },
    { id: 16, phone: '13500135001', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-13 15:30:21' },
    { id: 17, phone: '13400134001', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-13 16:45:33' },
    { id: 18, phone: '18900189001', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-13 17:12:05' },
    { id: 19, phone: '18800188001', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-13 18:30:45' },
    { id: 20, phone: '18700187001', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-13 19:15:12' }
  ],
  3: [
    { id: 1, phone: '13800138000', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-14 09:30:15' },
    { id: 2, phone: '13900139000', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-14 10:15:22' },
    { id: 3, phone: '13700137000', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-14 11:08:45' },
    { id: 4, phone: '13600136000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-14 14:20:11' },
    { id: 5, phone: '13500135000', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-14 15:30:21' },
    { id: 6, phone: '13400134000', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-14 16:45:33' },
    { id: 7, phone: '18900189000', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-14 17:12:05' },
    { id: 8, phone: '18800188000', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-14 18:30:45' },
    { id: 9, phone: '18700187000', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-14 19:15:12' },
    { id: 10, phone: '18600186000', content: '您的验证码是：332211，有效期5分钟。', status: 1, sendTime: '2025-05-14 20:08:45' },
    { id: 11, phone: '18500185000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-14 21:30:21' },
    { id: 12, phone: '13800138001', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-13 09:30:15' },
    { id: 13, phone: '13900139001', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-13 10:15:22' },
    { id: 14, phone: '13700137001', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-13 11:08:45' },
    { id: 15, phone: '13600136001', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-13 14:20:11' },
    { id: 16, phone: '13500135001', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-13 15:30:21' },
    { id: 17, phone: '13400134001', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-13 16:45:33' },
    { id: 18, phone: '18900189001', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-13 17:12:05' },
    { id: 19, phone: '18800188001', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-13 18:30:45' },
    { id: 20, phone: '18700187001', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-13 19:15:12' }
  ]
};

// 查询表单数据
const statsForm = reactive({
  appId: '',
  startDate: '',
  endDate: ''
});

// 活跃标签页
const activeTab = ref('daily');

// 定义统计数据类型
interface DailyStats {
  date: string;
  totalCount: number;
  successCount: number;
  failureCount: number;
  successRate: string;
}

// 每日统计列表
const dailyStatsList = ref<DailyStats[]>([]);

// 发送明细列表
const sendDetailsList = ref<SendDetail[]>([]);

// 明细分页信息
const detailsPagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
});

// ECharts实例
let dailyChartInstance: echarts.ECharts | null = null;

// 模拟每日发送量数据
const mockDailyStats = [
  { date: '2025-05-01', totalCount: 120, successCount: 115, failureCount: 5, successRate: '95.8%' },
  { date: '2025-05-02', totalCount: 180, successCount: 172, failureCount: 8, successRate: '95.6%' },
  { date: '2025-05-03', totalCount: 240, successCount: 235, failureCount: 5, successRate: '97.9%' },
  { date: '2025-05-04', totalCount: 150, successCount: 142, failureCount: 8, successRate: '94.7%' },
  { date: '2025-05-05', totalCount: 210, successCount: 203, failureCount: 7, successRate: '96.7%' },
  { date: '2025-05-06', totalCount: 190, successCount: 185, failureCount: 5, successRate: '97.4%' },
  { date: '2025-05-07', totalCount: 220, successCount: 213, failureCount: 7, successRate: '96.8%' },
  { date: '2025-05-08', totalCount: 250, successCount: 242, failureCount: 8, successRate: '96.8%' },
  { date: '2025-05-09', totalCount: 170, successCount: 165, failureCount: 5, successRate: '97.1%' },
  { date: '2025-05-10', totalCount: 200, successCount: 192, failureCount: 8, successRate: '96.0%' },
  { date: '2025-05-11', totalCount: 230, successCount: 225, failureCount: 5, successRate: '97.8%' },
  { date: '2025-05-12', totalCount: 180, successCount: 174, failureCount: 6, successRate: '96.7%' },
  { date: '2025-05-13', totalCount: 210, successCount: 205, failureCount: 5, successRate: '97.6%' },
  { date: '2025-05-14', totalCount: 240, successCount: 232, failureCount: 8, successRate: '96.7%' }
];

// 模拟发送明细数据
const mockSendDetails = [
  { id: 1, phone: '13800138000', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-07 09:30:15' },
  { id: 2, phone: '13900139000', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-07 10:15:22' },
  { id: 3, phone: '13700137000', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-07 11:08:45' },
  { id: 4, phone: '13600136000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-07 14:20:11' },
  { id: 5, phone: '13500135000', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-07 15:30:21' },
  { id: 6, phone: '13400134000', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-07 16:45:33' },
  { id: 7, phone: '18900189000', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-07 17:12:05' },
  { id: 8, phone: '18800188000', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-07 18:30:45' },
  { id: 9, phone: '18700187000', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-07 19:15:12' },
  { id: 10, phone: '18600186000', content: '您的验证码是：332211，有效期5分钟。', status: 1, sendTime: '2025-05-07 20:08:45' },
  { id: 11, phone: '18500185000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-07 21:30:21' },
  { id: 12, phone: '13800138000', content: '您的验证码是：123456，有效期5分钟。', status: 1, sendTime: '2025-05-07 09:30:15' },
  { id: 13, phone: '13900139000', content: '您的订单已发货，预计明天送达。', status: 1, sendTime: '2025-05-07 10:15:22' },
  { id: 14, phone: '13700137000', content: '您的账户已充值成功，余额为100元。', status: 1, sendTime: '2025-05-07 11:08:45' },
  { id: 15, phone: '13600136000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-07 14:20:11' },
  { id: 16, phone: '13500135000', content: '您的验证码是：654321，有效期5分钟。', status: 0, sendTime: '2025-05-07 15:30:21' },
  { id: 17, phone: '13400134000', content: '您的订单已取消，退款将在3个工作日内到账。', status: 1, sendTime: '2025-05-07 16:45:33' },
  { id: 18, phone: '18900189000', content: '您的验证码是：987654，有效期5分钟。', status: 1, sendTime: '2025-05-07 17:12:05' },
  { id: 19, phone: '18800188000', content: '您的账户已被冻结，请联系客服解冻。', status: 1, sendTime: '2025-05-07 18:30:45' },
  { id: 20, phone: '18700187000', content: '您的密码已重置，请登录后修改密码。', status: 1, sendTime: '2025-05-07 19:15:12' },
  { id: 21, phone: '18600186000', content: '您的验证码是：332211，有效期5分钟。', status: 1, sendTime: '2025-05-07 20:08:45' },
  { id: 22, phone: '18500185000', content: '您的快递已签收，感谢您的购买。', status: 1, sendTime: '2025-05-07 21:30:21' }
];

// 处理查询统计
const handleQueryStats = () => {
  // 根据选择的应用ID加载模拟数据
  const appId = statsForm.appId;
  dailyStatsList.value = appDailyStats[appId] || mockDailyStats;
  // 更新图表
  updateStatsChart();
  // 提示用户
  ElMessage.success('查询成功');
};

// 处理重置查询条件
const handleResetStats = () => {
  // 重置表单
  statsForm.appId = '';
  statsForm.startDate = '';
  statsForm.endDate = '';
  // 清空数据
  dailyStatsList.value = [];
  sendDetailsList.value = [];
  // 重置分页
  detailsPagination.page = 1;
  detailsPagination.total = 0;
};

// 处理查看明细
const handleViewDetails = () => {
  // 切换到明细标签页
  activeTab.value = 'details';
  // 根据选择的应用ID加载模拟数据
  const appId = statsForm.appId;
  sendDetailsList.value = appSendDetails[appId] || mockSendDetails;
  detailsPagination.total = sendDetailsList.value.length;
  // 提示用户
  ElMessage.success('查看明细成功');
};

// 处理明细分页大小变化
const handleDetailsSizeChange = (val: number) => {
  detailsPagination.pageSize = val;
  // 这里可以重新查询数据
};

// 处理明细当前页变化
const handleDetailsCurrentChange = (val: number) => {
  detailsPagination.page = val;
  // 这里可以重新查询数据
};

// 处理标签页切换
const handleTabChange = (tabName: string) => {
  if (tabName === 'daily' && dailyStatsList.value.length > 0) {
    // 更新图表
    updateStatsChart();
  }
};

// 初始化统计图表
const initStatsChart = () => {
  const chartDom = document.querySelector('.chart-container') as HTMLElement;
  if (!chartDom) return;
  dailyChartInstance = echarts.init(chartDom);
  // 监听窗口大小变化
  window.addEventListener('resize', () => {
    if (dailyChartInstance) {
      dailyChartInstance.resize();
    }
  });
};

// 更新统计图表
const updateStatsChart = () => {
  if (!dailyChartInstance || dailyStatsList.value.length === 0) return;
  // 处理图表数据
  const dates = dailyStatsList.value.map(item => item.date);
  const totalCounts = dailyStatsList.value.map(item => item.totalCount);
  const successCounts = dailyStatsList.value.map(item => item.successCount);
  const failureCounts = dailyStatsList.value.map(item => item.failureCount);
  // 配置图表选项
  const option = {
    tooltip: {
      trigger: 'axis'
    },
    legend: {
      data: ['总发送量', '成功发送量', '失败发送量']
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: dates
    },
    yAxis: {
      type: 'value'
    },
    series: [
        { name: '总发送量', type: 'line', data: totalCounts, smooth: true },
      {
        name: '成功发送量',
        type: 'line',
        data: successCounts,
        smooth: true
      },
      {
        name: '失败发送量',
        type: 'line',
        data: failureCounts,
        smooth: true
      }
    ]
  };
  // 设置图表选项
  dailyChartInstance.setOption(option);
};

// 挂载时初始化
onMounted(() => {
  initStatsChart();
});

// 卸载时销毁
onUnmounted(() => {
  if (dailyChartInstance) {
    dailyChartInstance.dispose();
    dailyChartInstance = null;
  }
});
</script>

<style scoped>
.sms-stats-container {
  padding: 20px;
}

.stats-header {
  margin-bottom: 20px;
}

.stats-tabs {
  margin-top: 20px;
}

.chart-container {
  margin-top: 20px;
}
</style>