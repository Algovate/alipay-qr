# 开发指南

本项目使用 [uv](https://docs.astral.sh/uv/) 作为Python包管理器和虚拟环境管理工具，集成了支付宝支付功能的智能聊天机器人。

## 🚀 快速开始

### 1. 安装 uv
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# 或使用包管理器
brew install uv  # macOS
pip install uv   # 使用pip
```

### 2. 设置项目环境
```bash
# 克隆/进入项目目录
cd alipay-qr

# 创建虚拟环境（如果不存在）
uv venv

# 安装项目依赖
uv sync
# 或者从requirements.txt安装
uv pip install -r requirements.txt
```

### 3. 运行项目
```bash
# 直接使用uv运行主应用
uv run app.py

# 或使用传统方式
python app.py
```

## 🛠️ 开发工作流

### 包管理
```bash
# 安装新包
uv add package-name

# 安装开发依赖
uv add --dev pytest black flake8

# 移除包
uv remove package-name

# 更新所有包
uv sync --upgrade

# 查看已安装包
uv pip list

# 查看包信息
uv pip show package-name
```

### 虚拟环境管理
```bash
# 查看虚拟环境信息
uv venv --help

# 重建虚拟环境
rm -rf .venv
uv venv
uv sync

# 激活虚拟环境（如需要）
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

### 代码质量工具
```bash
# 格式化代码
black .

# 检查代码风格
flake8 .

# 运行测试
pytest

# 类型检查
mypy .
```

## 📁 项目结构

```
alipay-qr/
├── .venv/                 # uv虚拟环境
├── .gitignore             # Git忽略文件
├── pyproject.toml         # 项目配置文件
├── requirements.txt       # 依赖锁定文件
├── uv.lock               # uv锁定文件
├── app.py                # 主应用程序
├── alipay_config.py      # 支付宝配置管理
├── alipay_service.py      # 支付服务实现
├── README.md             # 项目说明
├── DEVELOPMENT.md        # 本开发指南
└── ALIPAY_SETUP.md       # 支付宝配置指南
```

## 🔧 配置说明

### pyproject.toml
项目的主要配置文件，包含：
- **项目元数据**: 名称、版本、描述
- **依赖声明**: 核心依赖和开发依赖
- **Python版本**: 要求Python 3.8+
- **工具配置**: uv特定配置

### 核心依赖
- **gradio>=4.0.0**: Web界面框架
- **qrcode[pil]>=7.0.0**: 二维码生成
- **Pillow>=8.0.0**: 图像处理
- **python-dotenv>=1.0.1**: 环境变量管理
- **alipay-sdk-python==3.7.796**: 支付宝官方SDK

### 开发依赖
- **pytest>=7.0.0**: 测试框架
- **black>=22.0.0**: 代码格式化
- **flake8>=5.0.0**: 代码检查

## 🏗️ 架构设计

### 模块结构
- **app.py**: 主应用程序，包含Gradio界面和聊天逻辑
- **alipay_config.py**: 支付宝配置管理，处理环境变量和配置
- **alipay_service.py**: 支付服务实现，封装支付宝API调用

### 设计模式
- **服务层模式**: 分离业务逻辑和配置
- **配置管理**: 环境变量驱动的配置
- **错误处理**: 优雅的降级机制（演示模式）

## 🔒 环境配置

### 开发环境
```bash
# 创建环境变量文件
cp env_example.txt .env

# 编辑配置
nano .env
```

### 生产环境
- 使用HTTPS
- 配置真实域名
- 设置支付回调验证
- 实现订单状态管理

## 🧪 测试

### 运行测试
```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/test_alipay.py

# 生成覆盖率报告
pytest --cov=.
```

### 测试结构
```
tests/
├── test_chatbot.py      # 聊天功能测试
├── test_alipay.py       # 支付功能测试
└── test_config.py       # 配置测试
```

## 🚀 部署

### 本地部署
```bash
# 开发模式
uv run app.py

# 生产模式
uv run app.py --server-name 0.0.0.0 --server-port 7860
```

### Docker部署
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .

RUN pip install uv
RUN uv venv
RUN uv sync

EXPOSE 7860
CMD ["uv", "run", "app.py"]
```

## 🐛 常见问题

### Q: 如何在现有项目中迁移到uv？
A: 
```bash
uv venv
uv pip install -r requirements.txt
```

### Q: 如何导出requirements.txt？
A:
```bash
uv pip freeze > requirements.txt
```

### Q: 如何处理依赖冲突？
A: uv有强大的依赖解析器，通常会自动解决。如有问题：
```bash
uv sync --refresh
```

### Q: Gradio兼容性问题？
A: 参考项目中的兼容性指南，避免使用已弃用的参数。

### Q: 支付宝支付配置问题？
A: 参考 [ALIPAY_SETUP.md](ALIPAY_SETUP.md) 获取详细配置指南。

## 📚 更多资源

- [uv 官方文档](https://docs.astral.sh/uv/)
- [Python项目配置指南](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
- [Gradio 文档](https://gradio.app/docs/)
- [支付宝开放平台](https://open.alipay.com/)
- [支付宝SDK文档](https://github.com/fzlee/alipay-sdk-python)
