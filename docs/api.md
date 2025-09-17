---
noteId: "c96591e093a111f0a183b9f763650e5a"
tags: []

---

# API 文档

本文档详细描述了 Alipay QR Chatbot 的 API 接口和功能模块。

## 📋 目录

- [聊天机器人 API](#聊天机器人-api)
- [支付宝支付 API](#支付宝支付-api)
- [配置管理 API](#配置管理-api)
- [错误处理](#错误处理)
- [示例代码](#示例代码)

## 🤖 聊天机器人 API

### chatbot_response(message, history)

智能聊天机器人响应函数。

**参数:**
- `message` (str): 用户输入的消息
- `history` (list): 对话历史，格式为 `[[user_msg, bot_msg], ...]`

**返回值:**
- `str`: 机器人的回复消息

**支持的关键词:**
- 问候: "你好", "Hello", "Hi"
- 告别: "再见", "Bye"
- 感谢: "谢谢", "Thank you"
- 询问名字: "你叫什么名字？"
- 询问时间: "现在几点了？", "What time is it?"
- 询问天气: "天气怎么样？"

**示例:**
```python
response = chatbot_response("你好", [])
print(response)  # "你好！很高兴见到您！有什么我可以帮助您的吗？"
```

## 💰 支付宝支付 API

### generate_alipay_qr(amount, subject)

生成支付宝支付二维码。

**参数:**
- `amount` (float): 支付金额，默认 0.01
- `subject` (str): 支付主题，默认 "聊天机器人订阅"

**返回值:**
- `tuple`: (qr_image, order_id, payment_url)
  - `qr_image`: PIL Image 对象，二维码图像
  - `order_id`: 订单号
  - `payment_url`: 支付链接

**示例:**
```python
qr_img, order_id, payment_url = generate_alipay_qr(0.01, "测试支付")
```

### AlipayService 类

#### create_qr_payment(amount, subject)

创建二维码支付订单。

**参数:**
- `amount` (float): 支付金额
- `subject` (str): 支付主题

**返回值:**
- `tuple`: (qr_image, order_id, payment_url)

**异常:**
- `AlipayError`: 支付宝API调用失败
- `ConfigError`: 配置不完整

#### verify_payment(out_trade_no)

查询支付状态。

**参数:**
- `out_trade_no` (str): 商户订单号

**返回值:**
- `dict`: 支付状态信息
  - `status`: 支付状态 ("TRADE_SUCCESS", "WAIT_BUYER_PAY", "TRADE_CLOSED")
  - `amount`: 支付金额
  - `trade_no`: 支付宝交易号

#### verify_notify(data)

验证支付回调通知。

**参数:**
- `data` (dict): 回调数据

**返回值:**
- `bool`: 验证是否成功

## ⚙️ 配置管理 API

### AlipayConfig 类

#### load_config()

加载环境变量配置。

**返回值:**
- `dict`: 配置信息

#### is_configured()

检查配置是否完整。

**返回值:**
- `bool`: 配置是否完整

#### get_client()

获取支付宝客户端实例。

**返回值:**
- `DefaultAlipayClient`: 支付宝客户端对象

**异常:**
- `ConfigError`: 配置不完整时抛出

## 🚨 错误处理

### 异常类型

#### AlipayError
支付宝API调用异常。

```python
class AlipayError(Exception):
    def __init__(self, message, code=None):
        self.message = message
        self.code = code
```

#### ConfigError
配置错误异常。

```python
class ConfigError(Exception):
    def __init__(self, message):
        self.message = message
```

### 错误处理示例

```python
try:
    qr_img, order_id, payment_url = generate_alipay_qr(0.01, "测试")
except AlipayError as e:
    print(f"支付错误: {e.message}")
except ConfigError as e:
    print(f"配置错误: {e.message}")
```

## 📝 示例代码

### 基本聊天功能

```python
import gradio as gr
from app import chatbot_response

def chat_interface(message, history):
    """聊天界面处理函数"""
    if not message.strip():
        return history, ""
    
    # 获取机器人回复
    response = chatbot_response(message, history)
    
    # 更新对话历史
    history.append([message, response])
    
    return history, ""

# 创建Gradio界面
with gr.Blocks() as demo:
    chatbot = gr.Chatbot(value=[], height=400)
    msg = gr.Textbox(placeholder="输入消息...")
    msg.submit(chat_interface, [msg, chatbot], [chatbot, msg])
```

### 支付功能集成

```python
from alipay_service import alipay_service
from alipay_config import alipay_config

def handle_subscription():
    """处理订阅功能"""
    try:
        # 生成支付二维码
        qr_img, order_id, payment_url = alipay_service.create_qr_payment(
            amount=0.01,
            subject="聊天机器人订阅"
        )
        
        return (
            gr.update(visible=True, value=qr_img),  # 显示二维码
            gr.update(visible=True),                 # 显示支付信息
            f"订单号: {order_id}",                    # 订单信息
            gr.update(visible=True)                  # 显示确认按钮
        )
    except Exception as e:
        return (
            gr.update(visible=False),
            gr.update(visible=False),
            f"支付失败: {str(e)}",
            gr.update(visible=False)
        )

def verify_payment_status(order_id):
    """验证支付状态"""
    try:
        result = alipay_service.verify_payment(order_id)
        if result['status'] == 'TRADE_SUCCESS':
            return "✅ 支付成功！"
        else:
            return f"支付状态: {result['status']}"
    except Exception as e:
        return f"查询失败: {str(e)}"
```

### 环境配置

```python
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 支付宝配置
ALIPAY_CONFIG = {
    'app_id': os.getenv('ALIPAY_APP_ID'),
    'private_key': os.getenv('ALIPAY_PRIVATE_KEY'),
    'public_key': os.getenv('ALIPAY_PUBLIC_KEY'),
    'sandbox': os.getenv('ALIPAY_SANDBOX', 'false').lower() == 'true',
    'notify_url': os.getenv('ALIPAY_NOTIFY_URL'),
    'return_url': os.getenv('ALIPAY_RETURN_URL')
}
```

## 🔧 开发指南

### 添加新的聊天功能

```python
def chatbot_response(message, history):
    message_lower = message.lower()
    
    # 添加新的关键词检测
    if "天气" in message_lower:
        return "今天天气不错，适合聊天！"
    elif "推荐" in message_lower:
        return "我推荐您试试我们的订阅功能！"
    
    # 默认回复
    return random.choice(default_responses)
```

### 自定义支付金额

```python
def create_custom_payment(amount, subject):
    """创建自定义金额的支付"""
    if amount < 0.01:
        raise ValueError("支付金额不能少于0.01元")
    
    return alipay_service.create_qr_payment(amount, subject)
```

### 支付回调处理

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/alipay/notify', methods=['POST'])
def alipay_notify():
    """处理支付宝回调通知"""
    data = request.form.to_dict()
    
    try:
        # 验证回调签名
        if alipay_service.verify_notify(data):
            # 处理支付成功逻辑
            order_id = data.get('out_trade_no')
            # 更新订单状态
            # 发送确认邮件
            return "success"
        else:
            return "fail"
    except Exception as e:
        print(f"回调处理错误: {e}")
        return "fail"
```

## 📚 相关资源

- [Gradio 文档](https://gradio.app/docs/)
- [支付宝开放平台](https://open.alipay.com/)
- [支付宝SDK文档](https://github.com/fzlee/alipay-sdk-python)
- [Python环境变量管理](https://python-dotenv.readthedocs.io/)

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进 API 文档！
