#!/usr/bin/env python3
"""
飞书推送脚本
将财经新闻推送到飞书
"""

import json
import os
import sys
from datetime import datetime

# 飞书配置
WEBHOOK_URL = os.environ.get('FEISHU_WEBHOOK_URL', '')
USER_ID = os.environ.get('FEISHU_USER_ID', 'ou_d2cc6160a2615a2a0ebb42a0464e5977')

# 文件路径
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
NEWS_FILE = os.path.join(SCRIPT_DIR, 'data', 'news.json')
SENT_FILE = os.path.join(SCRIPT_DIR, 'data', 'sent_news.json')

def load_news():
    """加载新闻数据"""
    if not os.path.exists(NEWS_FILE):
        print("没有新闻数据文件")
        return []
    
    with open(NEWS_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    return data.get('news', [])

def load_sent():
    """加载已发送记录"""
    if not os.path.exists(SENT_FILE):
        return set()
    
    with open(SENT_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    return set(data.get('sent_ids', []))

def save_sent(sent_ids):
    """保存已发送记录"""
    os.makedirs(os.path.dirname(SENT_FILE), exist_ok=True)
    with open(SENT_FILE, 'w', encoding='utf-8') as f:
        json.dump({'sent_ids': list(sent_ids)}, f)

def get_tag_emoji(tag):
    """获取标签Emoji"""
    tag_map = {
        '能源': '🟢',
        '宏观': '🟡',
        '美股': '🔵',
        'A股': '🔴',
        '港股': '🟠',
        '政策': '🟣',
        '基金': '💰',
        '房产': '🏠',
        '综合': '📌'
    }
    return tag_map.get(tag, '📌')

def format_news_card(news, index):
    """格式化单条新闻卡片"""
    tag_emoji = get_tag_emoji(news.get('tag', '综合'))
    
    card = {
        "tag": "div",
        "text": {
            "tag": "lark_md",
            "content": f"{tag_emoji} **{news['title']}**"
        }
    }
    
    summary = news.get('summary', '')
    if not summary and len(news.get('title', '')) > 30:
        summary = news['title'][30:] + '...'
    
    elements = [
        {
            "tag": "div",
            "text": {
                "tag": "lark_md",
                "content": f"**{tag_emoji} {news.get('tag', '综合')} {news['title']}**"
            }
        },
        {
            "tag": "div",
            "text": {
                "tag": "lark_md",
                "content": summary[:150] + ('...' if len(summary) > 150 else '')
            }
        },
        {
            "tag": "div",
            "text": {
                "tag": "lark_md",
                "content": f"⏰ 最近更新  📰 {news.get('source', '财经')}"
            }
        },
        {
            "tag": "action",
            "actions": [
                {
                    "tag": "button",
                    "text": {
                        "tag": "plain_text",
                        "content": "📖 阅读原文"
                    },
                    "type": "primary",
                    "url": news['url']
                }
            ]
        }
    ]
    
    if index > 0:
        elements.insert(0, {"tag": "div", "text": {"tag": "lark_md", "content": ""}})
    
    return elements

def generate_message(news_list):
    """生成飞书消息"""
    if not news_list:
        return None
    
    elements = []
    
    # 标题
    today = datetime.now().strftime('%m月%d日')
    elements.append({
        "tag": "header",
        "title": {
            "tag": "plain_text",
            "content": f"📰 财经日报 · {today}"
        },
        "template": "green"
    })
    
    # 添加新闻卡片
    for i, news in enumerate(news_list[:5]):
        elements.extend(format_news_card(news, i))
    
    # 底部
    elements.append({
        "tag": "div",
        "text": {
            "tag": "lark_md",
            "content": ""
        }
    })
    
    message = {
        "msg_type": "interactive",
        "card": {
            "config": {
                "wide_screen_mode": True
            },
            "elements": elements
        }
    }
    
    return message

def send_to_feishu(message):
    """发送消息到飞书"""
    if not WEBHOOK_URL:
        print("未配置飞书Webhook")
        return False
    
    try:
        import requests
        resp = requests.post(WEBHOOK_URL, json=message, timeout=10)
        result = resp.json()
        
        if result.get('code') == 0:
            print("飞书消息发送成功!")
            return True
        else:
            print(f"发送失败: {result}")
            return False
    except Exception as e:
        print(f"发送失败: {e}")
        return False

def main():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 开始推送...")
    
    # 加载新闻
    news_list = load_news()
    if not news_list:
        print("没有新闻可推送")
        return
    
    # 加载已发送记录
    sent_ids = load_sent()
    
    # 筛选未发送的新闻
    unsent_news = [n for n in news_list if n.get('id', n['url']) not in sent_ids]
    
    if not unsent_news:
        print("没有新新闻可推送")
        return
    
    print(f"有 {len(unsent_news)} 条新新闻")
    
    # 生成消息
    message = generate_message(unsent_news)
    if not message:
        print("消息生成失败")
        return
    
    # 发送
    if send_to_feishu(message):
        # 更新已发送记录
        for news in unsent_news[:5]:
            sent_ids.add(news.get('id', news['url']))
        save_sent(sent_ids)
        print("推送完成!")

if __name__ == '__main__':
    main()