# Alipay QR Chatbot

一个集成了支付宝支付功能的智能聊天机器人，基于 Gradio 框架构建，支持真实的支付宝扫码支付。

## ✨ 功能特性

### 🤖 智能对话
- **多语言支持**: 中英文对话
- **智能回复**: 基于关键词的智能响应
- **上下文理解**: 支持对话历史管理
- **实时交互**: 流畅的用户体验

### 💰 支付集成
- **真实支付宝API**: 集成官方 SDK
- **扫码支付**: 生成真实支付二维码
- **支付状态查询**: 实时查询支付结果
- **演示模式**: 未配置时自动降级
- **沙箱支持**: 开发测试环境

### 🎨 用户界面
- **响应式设计**: 适配各种设备
- **现代化UI**: 基于 Gradio 5.x
- **直观操作**: 简单易用的交互
- **实时反馈**: 即时状态更新

## 🚀 快速开始

### 环境要求
- Python 3.8+
- uv (推荐) 或 pip

### 安装依赖

#### 使用 uv（推荐）
```bash
# 安装 uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 创建虚拟环境
uv venv

# 安装依赖
uv sync
```

#### 传统方式
```bash
pip install -r requirements.txt
```

### 运行应用

#### 使用 uv 运行
```bash
uv run app.py
```

#### 传统方式
```bash
# 激活虚拟环境
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\activate  # Windows

python app.py
```

访问 `http://127.0.0.1:7860` 开始使用。

## 💬 对话功能

### 支持的对话类型
- **问候**: "你好"、"Hello"、"Hi"
- **告别**: "再见"、"Bye"
- **感谢**: "谢谢"、"Thank you"
- **询问名字**: "你叫什么名字？"
- **询问时间**: "现在几点了？"、"What time is it?"
- **询问天气**: "天气怎么样？"
- **其他话题**: 智能随机回复

### 使用方法
1. 在输入框中输入消息
2. 点击"发送"或按回车键
3. 机器人会智能回复
4. 点击"清空对话"清除历史

## 💳 支付功能

### 当前状态
- **演示模式**: 显示 "⚠️ 演示模式"
- **真实支付**: 配置后显示 "✅ 真实支付"

### 支付流程
1. **点击订阅**: 展开订阅面板
2. **生成二维码**: 系统生成支付二维码
3. **扫码支付**: 使用支付宝扫码
4. **查询状态**: 点击"查询状态"按钮
5. **确认支付**: 支付成功后点击"确认支付"

### 配置真实支付
参考 [ALIPAY_SETUP.md](ALIPAY_SETUP.md) 获取详细配置指南。

## 📁 项目结构

```
alipay-qr/
├── app.py                 # 主应用程序
├── alipay_config.py       # 支付宝配置管理
├── alipay_service.py      # 支付服务实现
├── pyproject.toml         # 项目配置
├── requirements.txt       # 依赖列表
├── uv.lock               # 依赖锁定文件
├── README.md             # 项目说明
├── DEVELOPMENT.md        # 开发指南
└── ALIPAY_SETUP.md       # 支付宝配置指南
```

## 🛠️ 技术栈

### 核心框架
- **Gradio 5.46.0**: Web界面框架
- **Python 3.8+**: 后端语言
- **uv**: 包管理和虚拟环境

### 支付集成
- **alipay-sdk-python 3.7.796**: 支付宝官方SDK
- **qrcode[pil] 7.0.0+**: 二维码生成
- **Pillow 8.0.0+**: 图像处理

### 开发工具
- **python-dotenv**: 环境变量管理
- **pytest**: 测试框架
- **black**: 代码格式化
- **flake8**: 代码检查

## 🔧 开发指南

### 环境管理
```bash
# 查看已安装包
uv pip list

# 添加新依赖
uv add package-name

# 更新依赖
uv sync --upgrade
```

### 代码质量
```bash
# 格式化代码
black .

# 检查代码
flake8 .

# 运行测试
pytest
```

详细开发指南请参考 [DEVELOPMENT.md](DEVELOPMENT.md)。

## 🔒 安全说明

### 生产环境要求
- ✅ 使用 HTTPS
- ✅ 配置真实域名
- ✅ 设置支付回调验证
- ✅ 实现订单状态管理
- ✅ 添加日志记录

### 当前限制
- ⚠️ 仅支持本地测试
- ⚠️ 需要配置真实密钥
- ⚠️ 回调地址需要公网可访问

## 📚 文档

- [开发指南](DEVELOPMENT.md) - 详细的开发环境设置和工作流
- [支付宝配置](ALIPAY_SETUP.md) - 真实支付功能配置指南
- [API文档](docs/api.md) - 详细的API接口文档

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

本项目仅用于学习和演示目的。
