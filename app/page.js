import { formatDistanceToNow } from 'date-fns'
import { zhCN } from 'date-fns/locale'

// 模拟数据 - 实际从API获取
const mockNews = [
  {
    id: '1',
    title: '国际能源署宣布释放4亿桶石油储备',
    summary: '当地时间11日，国际能源署（IEA）成员国同意释放4亿桶紧急石油储备，以稳定能源市场。尽管如此，市场仍担忧供应缺口难以弥补，国际原油价格继续大涨。',
    source: '东方财富',
    time: new Date(Date.now() - 1 * 60 * 60 * 1000).toISOString(),
    url: 'https://www.yicai.com/news/103081927.html',
    tag: '能源'
  },
  {
    id: '2',
    title: '美国2月CPI符合预期 美联储降息窗口又推迟',
    summary: '美国2月CPI同比上涨2.4%，符合预期但处于5年低位。交易员预计美联储下次降息将在9月，年内实施第二次降息概率约43%。',
    source: '东方财富',
    time: new Date(Date.now() - 1 * 60 * 60 * 1000).toISOString(),
    url: 'https://www.yicai.com/news/103082099.html',
    tag: '宏观'
  },
  {
    id: '3',
    title: '甲骨文涨超9% 特朗普将动用能源储备',
    summary: '霍尔木兹海峡持续阴云笼罩，道指跌超300点。甲骨文公布财报后股价大涨超9%，市场避险情绪升温。',
    source: '东方财富',
    time: new Date(Date.now() - 2 * 60 * 60 * 1000).toISOString(),
    url: 'https://www.yicai.com/news/103082023.html',
    tag: '美股'
  },
  {
    id: '4',
    title: '109项重大工程项目布局"十五五"新产业新赛道',
    summary: '不仅缓解了短期项目储备不足的问题，也为中长期发展拓展了新的投资空间。',
    source: '东方财富',
    time: new Date(Date.now() - 3 * 60 * 60 * 1000).toISOString(),
    url: 'https://www.yicai.com/news/103081851.html',
    tag: '政策'
  },
  {
    id: '5',
    title: '北交所IPO审核"加速跑"：单周5家企业上会',
    summary: '本周，北交所将密集召开5场上市委会议，这一数量创下年内单周新高。',
    source: '东方财富',
    time: new Date(Date.now() - 4 * 60 * 60 * 1000).toISOString(),
    url: 'https://www.yicai.com/news/103081781.html',
    tag: '股市'
  }
]

const tagColors = {
  '能源': '🟢',
  '宏观': '🟡',
  '美股': '🔵',
  '政策': '🟣',
  '股市': '🟠'
}

export default function Home() {
  return (
    <div style={{ maxWidth: '480px', margin: '0 auto', minHeight: '100vh', background: '#fff' }}>
      {/* 顶部导航 */}
      <header style={{
        position: 'sticky',
        top: 0,
        background: 'linear-gradient(135deg, #1a73e8 0%, #4285f4 100%)',
        color: '#fff',
        padding: '16px',
        zIndex: 100,
        boxShadow: '0 2px 8px rgba(0,0,0,0.1)'
      }}>
        <h1 style={{ margin: 0, fontSize: '18px', fontWeight: 600 }}>📰 财经日报</h1>
        <p style={{ margin: '4px 0 0', fontSize: '12px', opacity: 0.8 }}>
          {new Date().toLocaleDateString('zh-CN', { month: 'long', day: 'numeric', weekday: 'long' })}
        </p>
      </header>

      {/* 新闻列表 */}
      <main style={{ padding: '0' }}>
        {mockNews.map((news, index) => (
          <a 
            key={news.id}
            href={news.url}
            target="_blank"
            rel="noopener noreferrer"
            style={{
              display: 'block',
              padding: '16px',
              borderBottom: index < mockNews.length - 1 ? '1px solid #f0f0f0' : 'none',
              textDecoration: 'none',
              color: 'inherit'
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '8px' }}>
              <span style={{ 
                fontSize: '12px', 
                color: '#1a73e8',
                background: '#e8f0fe',
                padding: '2px 8px',
                borderRadius: '4px'
              }}>
                {tagColors[news.tag] || '📌'} {news.tag}
              </span>
              <span style={{ fontSize: '12px', color: '#999' }}>
                {formatDistanceToNow(new Date(news.time), { addSuffix: true, locale: zhCN })}
              </span>
            </div>
            <h2 style={{ margin: '0 0 8px', fontSize: '16px', fontWeight: 600, lineHeight: 1.4, color: '#333' }}>
              {news.title}
            </h2>
            <p style={{ margin: 0, fontSize: '14px', color: '#666', lineHeight: 1.5, display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical', overflow: 'hidden' }}>
              {news.summary}
            </p>
            <div style={{ marginTop: '8px', fontSize: '12px', color: '#999' }}>
              📰 {news.source}
            </div>
          </a>
        ))}
      </main>

      {/* 底部 */}
      <footer style={{ padding: '20px', textAlign: 'center', color: '#999', fontSize: '12px' }}>
        <p>📊 每天9:00-21:00每小时更新</p>
        <p style={{ marginTop: '4px', opacity: 0.6 }}>数据来源：东方财富 | 第一财经</p>
      </footer>
    </div>
  )
}