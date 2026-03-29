import logging
import os
import sys
import time

class infoFilter(logging.Filter):
    def filter(self, record):
        return record.levelno == logging.INFO

class errorFilter(logging.Filter):
    def filter(self, record):
        return record.levelno == logging.ERROR

class logger:
    #获取日志对象---定义类方法
    @classmethod
    def getlog(cls):

        #创建日志对象
        cls.logger = logging.getLogger(__name__)
        cls.logger.setLevel(logging.DEBUG)

        #保证logs文件已创建
        LOG_PATH = "./logs/"
        if not os.path.exists(LOG_PATH):
            os.mkdir(LOG_PATH)

        #将日志输出到日志文件中
        '''
        文件名:2026-03-25.log
            2026-03-25-info.log
            2026-03-25-err.log
        '''
        now = time.strftime("%Y-%m-%d")
        log_name = LOG_PATH + now + ".log"
        info_name = LOG_PATH + now + "-info.log"
        err_name = LOG_PATH + now + "-error.log"

        #创建文件处理器
        all_handler = logging.FileHandler(log_name,encoding="utf-8")
        info_handler = logging.FileHandler(info_name, encoding="utf-8")
        err_handler = logging.FileHandler(err_name, encoding="utf-8")

        #创建处理器，将日志输出到控制台
        streamHandler = logging.StreamHandler()



        #设置日志格式
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        all_handler.setFormatter(formatter)
        info_handler.setFormatter(formatter)
        err_handler.setFormatter(formatter)
        streamHandler.setFormatter(formatter)

        #添加过滤器
        info_handler.addFilter(infoFilter())
        err_handler.addFilter(errorFilter())

        cls.logger.addHandler(all_handler)
        cls.logger.addHandler(info_handler)
        cls.logger.addHandler(err_handler)
        cls.logger.addHandler(streamHandler)

        return cls.logger

