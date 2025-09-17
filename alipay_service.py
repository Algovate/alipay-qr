"""
支付宝支付服务模块
"""
import uuid
import qrcode
from datetime import datetime
from PIL import Image
from alipay_config import alipay_config
from alipay.aop.api.request.AlipayTradePrecreateRequest import AlipayTradePrecreateRequest
from alipay.aop.api.request.AlipayTradeQueryRequest import AlipayTradeQueryRequest

class AlipayService:
    """支付宝支付服务类"""

    def __init__(self):
        self.config = alipay_config

    def create_qr_payment(self, amount, subject="聊天机器人订阅", timeout_express="15m"):
        """
        创建扫码支付订单

        Args:
            amount: 支付金额（元）
            subject: 商品标题
            timeout_express: 超时时间

        Returns:
            tuple: (qr_code_image, order_id, qr_code_url)
        """
        # 生成唯一订单号
        order_id = f"ORDER_{datetime.now().strftime('%Y%m%d%H%M%S')}_{str(uuid.uuid4())[:8]}"

        if not self.config.is_configured():
            # 如果未配置，返回演示模式
            return self._create_demo_payment(order_id, amount, subject)

        try:
            # 创建预下单请求
            request = AlipayTradePrecreateRequest()
            request.biz_content = {
                "out_trade_no": order_id,
                "total_amount": str(amount),
                "subject": subject,
                "timeout_express": timeout_express,
            }
            request.notify_url = self.config.notify_url

            # 执行请求
            response = self.config.alipay.execute(request)

            if response.get("code") == "10000":
                qr_code_url = response.get("qr_code")
                qr_img = self._generate_qr_code(qr_code_url)
                return qr_img, order_id, qr_code_url
            else:
                print(f"创建支付订单失败: {response.get('msg', '未知错误')}")
                return self._create_demo_payment(order_id, amount, subject)

        except Exception as e:
            print(f"创建支付订单异常: {e}")
            # 失败时返回演示模式
            return self._create_demo_payment(order_id, amount, subject)

    def _create_demo_payment(self, order_id, amount, subject):
        """创建演示支付（未配置真实密钥时使用）"""
        demo_url = f"alipays://platformapi/startapp?appId=20000067&url=https://qr.alipay.com/fkx19999?amount={amount}&subject={subject}&order_id={order_id}"
        qr_img = self._generate_qr_code(demo_url)
        return qr_img, order_id, demo_url

    def _generate_qr_code(self, data):
        """生成二维码图片"""
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)

        # 创建二维码图像并转换为标准PIL Image
        qr_img = qr.make_image(fill_color="black", back_color="white")

        # 确保返回的是标准的PIL Image对象
        if hasattr(qr_img, '_img'):
            pil_img = qr_img._img
        else:
            pil_img = qr_img

        # 转换为RGB模式确保兼容性
        if pil_img.mode != 'RGB':
            pil_img = pil_img.convert('RGB')

        return pil_img

    def verify_payment(self, order_id):
        """
        查询支付状态

        Args:
            order_id: 订单号

        Returns:
            dict: 支付状态信息
        """
        if not self.config.is_configured():
            # 演示模式，模拟支付成功
            return {
                "status": "success",
                "trade_status": "TRADE_SUCCESS",
                "message": "演示模式：支付成功"
            }

        try:
            # 创建查询请求
            request = AlipayTradeQueryRequest()
            request.biz_content = {
                "out_trade_no": order_id
            }

            # 执行查询
            result = self.config.alipay.execute(request)

            if result.get("code") == "10000":
                trade_status = result.get("trade_status")
                if trade_status == "TRADE_SUCCESS":
                    return {
                        "status": "success",
                        "trade_status": trade_status,
                        "message": "支付成功"
                    }
                elif trade_status == "WAIT_BUYER_PAY":
                    return {
                        "status": "pending",
                        "trade_status": trade_status,
                        "message": "等待支付"
                    }
                else:
                    return {
                        "status": "failed",
                        "trade_status": trade_status,
                        "message": f"支付失败: {trade_status}"
                    }
            else:
                return {
                    "status": "error",
                    "message": f"查询失败: {result.get('msg', '未知错误')}"
                }

        except Exception as e:
            return {
                "status": "error",
                "message": f"查询异常: {str(e)}"
            }

    def verify_notify(self, data):
        """
        验证支付回调通知

        Args:
            data: 回调数据

        Returns:
            bool: 验证是否通过
        """
        if not self.config.is_configured():
            # 演示模式，总是返回True
            return True

        try:
            return self.config.alipay.verify(data, data.get('sign'))
        except Exception as e:
            print(f"验证回调失败: {e}")
            return False

# 全局服务实例
alipay_service = AlipayService()
