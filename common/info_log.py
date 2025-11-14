import logging


class AppiumLogger:
    """# Appium支持以下日志级别：
    # debug：输出详细的日志信息，通常用于调试。
    # info：输出一般的日志信息，通常用于运行时。
    # warn：输出警告信息，通常用于发现一些潜在的问题。
    # error：输出错误信息，通常用于发现一些严重的问题。
    # fatal：输出致命错误信息，通常用于发现一些非常严重的问题。
        # 打印日志实例
        obj_logger = AppiumLogger('/AppDemo/log/appium.log')
        obj_logger.log('info', 'Info message')
        obj_logger.log('warning', 'Warning message')
        obj_logger.log('error', 'Error message')
        obj_logger.log('critical', 'Critical message')
        obj_logger.log('debug', 'Debug message')
    """
    def __init__(self, log_file_path):
        # 设置日志名称
        self.logger = logging.getLogger('appium_logger')
        self.logger.setLevel(logging.DEBUG)
        # 写进文件
        file_handler = logging.FileHandler(log_file_path)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)

    def log(self, level, message):
        if level == 'debug':
            self.logger.debug(message)
        elif level == 'info':
            self.logger.info(message)
        elif level == 'warning':
            self.logger.warning(message)
        elif level == 'error':
            self.logger.error(message)
        elif level == 'critical':
            self.logger.critical(message)
