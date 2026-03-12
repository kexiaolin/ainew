# 财经日报移动端网站

类似微信公众号的移动端财经资讯网站，部署在Vercel上。

## 功能

- 📱 移动端优先设计，类似微信公众号阅读体验
- 📰 财经新闻采集（东方财富、第一财经、华尔街见闻）
- 🔔 飞书定时推送（每小时推送最新财经消息）
- ⏰ 自动抓取（9:00-21:00每小时）

## 技术栈

- Next.js 14 (App Router)
- Python 新闻抓取脚本
- Vercel Cron Jobs 定时任务

## 快速部署

### 1. 安装依赖

```bash
cd D:\ai_code\finance-news
pip install requests beautifulsoup4
npm install
```

### 2. 配置环境变量

复制 `.env.local.example` 为 `.env.local` 并配置：

```env
FEISHU_WEBHOOK_URL=你的飞书Webhook地址
FEISHU_USER_ID=你的飞书open_id
```

### 3. 本地测试

```bash
# 抓取新闻
python crawl_news.py

# 推送到飞书
python push_feishu.py

# 启动网站
npm run dev
```

### 4. 部署到Vercel

```bash
# 安装Vercel CLI
npm i -g vercel

# 登录
vercel login

# 部署
vercel --prod
```

## 项目结构

```
finance-news/
├── app/
│   ├── layout.js      # 根布局
│   └── page.js        # 首页（新闻列表）
├── crawl_news.py      # 新闻抓取脚本
├── push_feishu.py     # 飞书推送脚本
├── data/              # 数据存储
├── package.json
└── vercel.json        # Vercel配置
```

## 定时任务

在 `vercel.json` 中配置了Cron任务：
- 每小时抓取新闻
- 每天9:00-21:00推送

## 飞书Webhook获取

1. 打开飞书群 → 设置 → 群机器人
2. 添加自定义机器人
3. 复制Webhook地址

## 注意事项

- 首次部署后需要在Vercel后台配置环境变量
- 飞书机器人需要在群里添加
- 确保Webhook地址正确