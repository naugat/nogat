# -*- coding: utf-8 -*-
from akad.ttypes import ApplicationType
import re
import socket
import platform
LOGIN_PROVIDER = 1
LOGIN_LOCATION = socket.gethostbyname(socket.gethostname())
LOGIN_DEVICE_NAME = str(
	platform.python_implementation()) + "-" + str(platform.python_version())
class Config(object):
    LINE_HOST_DOMAIN            = 'https://legy-jp-addr.line.naver.jp:443'
    LINE_OBS_DOMAIN             = 'https://obs-sg.line-apps.com'
    LINE_TIMELINE_API           = 'https://gw.line.naver.jp/mh/api'
    LINE_TIMELINE_MH            = 'https://gw.line.naver.jp/mh'

    LINE_LOGIN_QUERY_PATH       = '/api/v4p/rs'
    LINE_AUTH_QUERY_PATH        = '/api/v4/TalkService.do'

    LINE_API_QUERY_PATH_FIR     = '/S4'
    LINE_POLL_QUERY_PATH_FIR    = '/P4'
    LINE_CALL_QUERY_PATH        = '/V4'
    LINE_CERTIFICATE_PATH       = '/Q'
    LINE_CHAN_QUERY_PATH        = '/CH4'
    LINE_SQUARE_QUERY_PATH      = '/SQS1'
    LINE_SHOP_QUERY_PATH        = '/SHOP4'

    CHANNEL_ID = {
        'LINE_TIMELINE': '1341209850',
    }

    APP_TYPE    = 'IOS'
    APP_VER     = '9.18.1'
    CARRIER     = '51089, 1-0'
    SYSTEM_NAME = 'IOS'
    SYSTEM_VER  = '12.4.1'
    IP_ADDR     = '8.8.8.8'
    EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")

    def __init__(self):
        self.APP_NAME = 'IOS\t9.18.1\tIOS\t12.4.1'
        self.USER_AGENT = 'Line/9.18.1'
