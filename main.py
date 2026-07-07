from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register
from astrbot.api import AstrBotConfig
from astrbot.api import logger

@register("test_log", "WsureDev", "用于测试日志模块的插件", "1.0.0")
class TestLogPlugin(Star):
    def __init__(self, context: Context, config: AstrBotConfig):
        super().__init__(context)
        self.config = config

    async def initialize(self):
        """可选择实现异步的插件初始化方法，当实例化该插件类之后会自动调用该方法。"""

    @filter.command("test_log")
    async def test_log(self, event: AstrMessageEvent):
        """测试日志模块，输出 debug 和 info 级别的日志。"""
        enable_debug: bool = self.config.get("enable_debug", False)

        if enable_debug:
            logger.debug("这是一条 debug 日志")

        logger.info("这是一条 info 日志")

        yield event.plain_result("日志已输出，请查看控制台。")

    async def terminate(self):
        """可选择实现异步的插件销毁方法，当插件被卸载/停用时会调用。"""
