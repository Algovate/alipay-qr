import gradio as gr
import random
import time
import json
import uuid
import qrcode
import io
import base64
import warnings
from datetime import datetime
from alipay_service import alipay_service
from alipay_config import alipay_config

# Suppress Gradio type parameter warning for compatibility
warnings.filterwarnings("ignore", message=".*type.*parameter.*", category=UserWarning)

def generate_alipay_qr(amount=0.01, subject="聊天机器人订阅"):
    """
    生成支付宝支付二维码
    使用真实的支付宝API（如果已配置）或演示模式
    """
    return alipay_service.create_qr_payment(amount, subject)

def chatbot_response(message, history):
    """
    简单的聊天机器人响应函数
    """
    # 预设一些回复
    responses = [
        "这是一个很有趣的问题！",
        "我理解您的观点。",
        "让我想想这个问题...",
        "很高兴和您聊天！",
        "您说得对，这确实值得思考。",
        "我正在学习如何更好地回答您的问题。",
        "这个话题很有意思，能告诉我更多吗？",
        "我会尽力帮助您！",
    ]

    # 模拟思考时间
    time.sleep(1)

    # 简单的关键词回复
    message_lower = message.lower()

    if "你好" in message_lower or "hello" in message_lower or "hi" in message_lower:
        return "你好！很高兴见到您！有什么我可以帮助您的吗？"
    elif "再见" in message_lower or "bye" in message_lower:
        return "再见！期待下次与您聊天！"
    elif "谢谢" in message_lower or "thank" in message_lower:
        return "不客气！很高兴能帮到您！"
    elif "名字" in message_lower or "name" in message_lower:
        return "我是一个简单的Gradio聊天机器人，您可以叫我小助手！"
    elif "天气" in message_lower or "weather" in message_lower:
        return "很抱歉，我无法获取实时天气信息，但希望您今天心情如天气一样美好！"
    elif "时间" in message_lower or "time" in message_lower:
        return f"现在的时间是：{time.strftime('%Y-%m-%d %H:%M:%S')}"
    else:
        # 随机选择一个回复
        return random.choice(responses)

# 创建Gradio界面
def create_chatbot():
    with gr.Blocks(
        title="智能聊天机器人 - 订阅版",
        theme=gr.themes.Soft(),
    ) as demo:

        gr.Markdown("# 💬 智能聊天机器人")

        # 使用Tabs来组织内容
        with gr.Tabs():
            # 聊天标签页
            with gr.Tab("💬 聊天"):
                # Using tuple format for compatibility with Gradio 5.46.0
                # Avoid type="messages" to prevent TypeError in this version
                chatbot = gr.Chatbot(
                    value=[["欢迎使用聊天机器人！", "👋 您好！我是您的智能助手。\n\n💡 **使用说明：**\n- 请先订阅高级功能才能开始聊天\n- 订阅后即可享受智能对话服务\n- 点击订阅标签页开始体验"]],
                    height=500,
                    show_copy_button=True,
                )

                with gr.Row():
                    msg = gr.Textbox(
                        placeholder="请先订阅才能使用聊天功能...",
                        show_label=False,
                        scale=4,
                        container=False,
                        interactive=False,
                        lines=2
                    )
                    submit_btn = gr.Button("发送", variant="primary", scale=1, interactive=False)
                    clear_btn = gr.Button("清空", variant="secondary", scale=1)

            # 订阅标签页
            with gr.Tab("💎 订阅服务"):
                # 主订阅区域
                with gr.Column():
                    # 标题区域
                    gr.Markdown("## 🚀 解锁智能聊天功能")
                    gr.Markdown("体验更智能的对话服务")

                    # 价格和功能信息
                    config_status = "✅ 真实支付" if alipay_config.is_configured() else "⚠️ 演示模式"
                    with gr.Row():
                        with gr.Column(scale=2):
                            with gr.Group():
                                gr.Markdown("### 💎 高级订阅")
                                gr.Markdown(f"**价格：¥0.01**")
                                gr.Markdown(f"**状态：{config_status}**")

                        with gr.Column(scale=3):
                            with gr.Group():
                                gr.Markdown("### ✨ 订阅后享受")
                                gr.Markdown("""
                                - 🤖 **智能对话服务** - 更自然的交流体验
                                - 💬 **个性化回复** - 根据您的喜好定制
                                - ⚡ **快速响应** - 毫秒级回复速度
                                - 🎯 **专业建议** - 深度分析和建议
                                """)

                    # 订阅按钮区域
                    with gr.Row():
                        subscribe_btn = gr.Button(
                            "🔥 立即订阅",
                            variant="primary",
                            size="lg"
                        )
                        subscription_status = gr.Textbox(
                            label="当前状态",
                            value="未订阅",
                            interactive=False,
                            scale=2
                        )

                # 支付区域
                with gr.Column(visible=False) as payment_section:
                    gr.Markdown("### 💳 完成支付")
                    gr.Markdown("请使用支付宝扫码完成支付")

                    with gr.Row():
                        with gr.Column(scale=1):
                            payment_qr = gr.Image(
                                label="支付二维码",
                                visible=False,
                                height=280
                            )

                        with gr.Column(scale=1):
                            payment_info = gr.Markdown(
                                value="",
                                visible=False
                            )

                    # 操作按钮区域
                    with gr.Row():
                        confirm_btn = gr.Button(
                            "✅ 确认支付",
                            variant="primary",
                            visible=False
                        )
                        check_btn = gr.Button(
                            "🔍 查询状态",
                            variant="secondary",
                            visible=False
                        )

        # 处理消息发送（仅订阅用户可用）
        def user_message(message, history, subscribed):
            if not subscribed:
                return "", history + [["请先订阅才能使用聊天功能", None]]
            return "", history + [[message, None]]

        def bot_message(history, subscribed):
            if not subscribed:
                if history and history[-1][1] is None:
                    history[-1][1] = "💡 订阅后即可享受智能聊天服务！"
                return history

            if history and history[-1][1] is None:
                user_msg = history[-1][0]
                bot_response = chatbot_response(user_msg, history)
                history[-1][1] = bot_response
            return history

        # 清空对话
        def clear_chat():
            return []

        # 存储当前订单ID和订阅状态
        current_order_id = gr.State("")
        is_subscribed = gr.State(False)

        # 处理订阅
        def handle_subscription():
            """处理订阅按钮点击"""
            qr_img, order_id, qr_code_url = generate_alipay_qr()

            # 更新状态
            current_order_id.value = order_id

            if alipay_config.is_configured():
                payment_instructions = f"""
                ### ✅ 真实支付环境

                **订单号：** `{order_id}`
                **金额：** ¥0.01

                > 请使用支付宝扫码完成支付
                """
            else:
                payment_instructions = f"""
                ### ⚠️ 演示模式

                **订单号：** `{order_id}`
                **金额：** ¥0.01

                > 演示模式，不会实际扣费
                """

            return (
                gr.update(visible=True, value=qr_img),  # 显示二维码
                gr.update(visible=True, value=payment_instructions),  # 显示支付信息
                "等待支付...",  # 更新状态
                gr.update(visible=True),  # 显示确认按钮
                gr.update(visible=True),  # 显示查询按钮
                gr.update(visible=True),  # 显示支付区域
                order_id  # 更新订单ID状态
            )

        # 确认支付
        def confirm_payment(order_id):
            """确认支付成功"""
            if alipay_config.is_configured():
                # 真实环境：查询支付状态
                result = alipay_service.verify_payment(order_id)
                if result["status"] == "success":
                    status_msg = "✅ 支付成功！订阅已激活"
                    subscribed = True
                else:
                    status_msg = f"❌ {result['message']}"
                    subscribed = False
            else:
                # 演示模式：直接成功
                status_msg = "✅ 订阅成功！(演示模式)"
                subscribed = True

            # 根据订阅状态更新UI
            if subscribed:
                msg_update = gr.update(
                    placeholder="输入消息...",
                    interactive=True
                )
                btn_update = gr.update(interactive=True)
            else:
                msg_update = gr.update(
                    placeholder="请先订阅才能使用聊天功能...",
                    interactive=False
                )
                btn_update = gr.update(interactive=False)

            return (
                gr.update(visible=False),  # 隐藏二维码
                gr.update(visible=False),  # 隐藏支付信息
                status_msg,  # 更新状态
                gr.update(visible=False),  # 隐藏确认按钮
                gr.update(visible=False),  # 隐藏查询按钮
                gr.update(visible=False),  # 隐藏支付区域
                subscribed,  # 更新订阅状态
                msg_update,   # 更新输入框
                btn_update    # 更新发送按钮
            )

        # 查询支付状态
        def check_payment_status(order_id):
            """查询支付状态"""
            if not order_id:
                return "❌ 没有订单信息"

            result = alipay_service.verify_payment(order_id)

            if result["status"] == "success":
                return "✅ 支付成功！"
            elif result["status"] == "pending":
                return "⏳ 等待支付中..."
            elif result["status"] == "failed":
                return f"❌ 支付失败: {result['message']}"
            else:
                return f"❓ 查询结果: {result['message']}"

        # 绑定事件
        msg.submit(user_message, [msg, chatbot, is_subscribed], [msg, chatbot]).then(
            bot_message, [chatbot, is_subscribed], chatbot
        )
        submit_btn.click(user_message, [msg, chatbot, is_subscribed], [msg, chatbot]).then(
            bot_message, [chatbot, is_subscribed], chatbot
        )
        clear_btn.click(clear_chat, outputs=chatbot)

        # 绑定订阅相关事件
        subscribe_btn.click(
            handle_subscription,
            outputs=[payment_qr, payment_info, subscription_status, confirm_btn, check_btn, payment_section, current_order_id]
        )
        confirm_btn.click(
            confirm_payment,
            inputs=[current_order_id],
            outputs=[payment_qr, payment_info, subscription_status, confirm_btn, check_btn, payment_section, is_subscribed, msg, submit_btn]
        )
        check_btn.click(
            check_payment_status,
            inputs=[current_order_id],
            outputs=[subscription_status]
        )

        # 底部提示信息
        gr.Markdown("""
        ---
        **💡 使用提示：** 订阅后可以尝试说：你好、时间、谢谢、天气等话题
        """)

    return demo

if __name__ == "__main__":
    demo = create_chatbot()
    demo.launch(
        server_name="0.0.0.0",  # 允许外部访问
        server_port=7860,       # 端口号
        share=False,            # 不创建公共链接
        debug=True,             # 开启调试模式
        show_error=True         # 显示错误信息
    )
