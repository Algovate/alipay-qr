"""
支付宝配置模块
"""
import os
from alipay.aop.api.DefaultAlipayClient import DefaultAlipayClient
from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class AlipayConfig:
    """支付宝配置类"""

    def __init__(self):
        # 从环境变量获取配置，如果没有则使用默认值（仅用于演示）
        self.app_id = os.getenv('ALIPAY_APP_ID', '2021000000000000')  # 替换为您的应用ID
        self.app_private_key = os.getenv('ALIPAY_PRIVATE_KEY', '')   # 应用私钥
        self.alipay_public_key = os.getenv('ALIPAY_PUBLIC_KEY', '')  # 支付宝公钥
        self.notify_url = os.getenv('ALIPAY_NOTIFY_URL', 'http://localhost:7860/alipay/notify')
        self.return_url = os.getenv('ALIPAY_RETURN_URL', 'http://localhost:7860/alipay/return')

        # 是否使用沙箱环境（开发测试）
        self.sandbox = os.getenv('ALIPAY_SANDBOX', 'true').lower() == 'true'

        # 初始化支付宝客户端
        self.alipay = self._init_alipay()

    def _init_alipay(self):
        """初始化支付宝客户端"""
        if not self.app_private_key or not self.alipay_public_key:
            # 如果没有配置密钥，返回None（演示模式）
            return None

        # 创建客户端配置
        config = AlipayClientConfig()
        config.server_url = "https://openapi.alipaydev.com/gateway.do" if self.sandbox else "https://openapi.alipay.com/gateway.do"
        config.app_id = self.app_id
        config.private_key = self.app_private_key
        config.alipay_public_key = self.alipay_public_key
        config.sign_type = "RSA2"

        return DefaultAlipayClient(config)

    def is_configured(self):
        """检查是否已正确配置"""
        return self.alipay is not None and self.app_private_key and self.alipay_public_key

# 全局配置实例
alipay_config = AlipayConfig()
