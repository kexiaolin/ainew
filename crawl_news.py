#!/usr/bin/env python3
"""
财经新闻抓取脚本 - 优化版
从东方财富API直接获取新闻
"""

import requests
from datetime import datetime, timedelta
import json
import os

NEWS_HOURS_LIMIT = 24
MAX_NEWS = 10
OUTPUT_FILE = os.path.join(os.path.dirname(__file__), 'data', 'news.json')

def get_eastmoney_api():
    """通过东方财富API获取新闻"""
    news_list = []
    
    # 东方财富新闻API
    urls = [
        # 证券要闻
        ('https://np-anotice-stock.eastmoney.com/EM_XRJFP_getZhongWenJiaoYi?clientSource=gw&plate=1&page=1&pageSize=20', '证券要闻'),
        # 全球财经
        ('https://np-anotice-stock.eastmoney.com/EM_XRJFP_getZhongWenJiaoYi?clientSource=gw&plate=3&page=1&pageSize=20', '全球财经'),
        # 个股公告
        ('https://np-anotice-stock.eastmoney.com/EM_XRJFP_getZhongWenJiaoYi?clientSource=gw&plate=2&page=1&pageSize=20', '个股公告'),
    ]
    
    for url, category in urls:
        try:
            resp = requests.get(url, timeout=10)
            data = resp.json()
            
            if data.get('Data'):
                for item in data['Data'][:10]:
                    title = item.get('title', '')
                    if not title or len(title) < 10:
                        continue
                    
                    # 生成文章URL
                    code = item.get('code', '')
                    date = item.get('date', '')[:8] if item.get('date') else ''
                    news_url = f"https://guba.eastmoney.com/news,{code}.html"
                    
                    news_list.append({
                        'id': f"{code}_{date}",
                        'title': title,
                        'url': news_url,
                        'source': '东方财富',
                        'time': item.get('date', datetime.now().strftime('%Y%m%d%H%M%S')),
                        'tag': categorize_news(title),
                        'summary': title  # 使用标题作为摘要
                    })
                    
        except Exception as e:
            print(f"API请求失败: {e}")
            continue
    
    return news_list

def get_sina_finance():
    """从新浪财经获取新闻"""
    news_list = []
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        # 新浪财经RSS
        resp = requests.get(
            'https://rss.sina.com.cn/财经/mobile/finance.xml',
            headers=headers, 
            timeout=10
        )
        
        import xml.etree.ElementTree as ET
        root = ET.fromstring(resp.content)
        
        for item in root.findall('.//item')[:15]:
            title = item.find('title')
            link = item.find('link')
            desc = item.find('description')
            
            if title is None:
                continue
                
            title_text = title.text or ''
            if len(title_text) < 10:
                continue
                
            news_list.append({
                'id': link.text[-20:] if link is not None else title_text[:10],
                'title': title_text,
                'url': link.text if link is not None else '',
                'source': '新浪财经',
                'time': datetime.now().isoformat(),
                'tag': categorize_news(title_text),
                'summary': (desc.text or '')[:150] if desc is not None else title_text
            })
            
    except Exception as e:
        print(f"新浪财经抓取失败: {e}")
    
    return news_list

def get_10jqka_news():
    """从同花顺获取新闻"""
    news_list = []
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        url = 'https://news.10jqka.com.cn/news/index/headline/ajax.shtml'
        resp = requests.get(url, headers=headers, timeout=10)
        data = resp.json()
        
        if data.get('data'):
            for item in data['data'][:15]:
                title = item.get('title', '')
                if not title or len(title) < 10:
                    continue
                
                news_list.append({
                    'id': str(item.get('id', '')),
                    'title': title,
                    'url': item.get('url', ''),
                    'source': '同花顺',
                    'time': item.get('pub_time', datetime.now().isoformat()),
                    'tag': categorize_news(title),
                    'summary': item.get('desc', '')[:150] or title
                })
                
    except Exception as e:
        print(f"同花顺抓取失败: {e}")
    
    return news_list

def categorize_news(title):
    """自动分类"""
    title_lower = title.lower()
    
    categories = {
        '能源': ['石油', '原油', '油价', '天然气', '汽油', 'iea', 'opec'],
        '宏观': ['cpi', 'ppi', 'gdp', '美联储', '降息', '加息', '利率', '通胀', '经济'],
        '美股': ['美股', '纳斯达克', '道琼斯', '标普', '苹果', '微软', '甲骨文', '特斯拉', '英伟达'],
        'A股': ['a股', '上证', '深证', '创业板', '科创板', '沪指', '股市', '大盘', '指数', 'a股'],
        '港股': ['港股', '恒生', '腾讯', '阿里巴巴', '港交所', '小米', '美团'],
        '政策': ['两会', '十五五', '规划', '国务院', '财政部', '证监会', '央行'],
        '基金': ['基金', 'etf', '公募', '私募', '理财'],
    }
    
    for cat, keywords in categories.items():
        if any(k in title_lower for k in keywords):
            return cat
    
    return '综合'

def main():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始抓取财经新闻...")
    
    all_news = []
    
    # 尝试多个来源
    print("抓取东方财富...")
    all_news.extend(get_eastmoney_api())
    
    print("抓取同花顺...")
    all_news.extend(get_10jqka_news())
    
    print(f"共抓取 {len(all_news)} 条")
    
    # 去重
    seen = set()
    unique_news = []
    for n in all_news:
        key = n['title'][:30]
        if key not in seen:
            seen.add(key)
            unique_news.append(n)
    
    all_news = unique_news[:MAX_NEWS]
    print(f"去重后 {len(all_news)} 条")
    
    # 保存
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump({
            'update_time': datetime.now().isoformat(),
            'news': all_news
        }, f, ensure_ascii=False, indent=2)
    
    print(f"已保存到 {OUTPUT_FILE}")
    
    # 打印前几条
    for i, n in enumerate(all_news[:3], 1):
        print(f"{i}. {n['title'][:40]}...")
    
    return all_news

if __name__ == '__main__':
    main()