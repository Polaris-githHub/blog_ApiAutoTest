#针对登录接口设计测试用例
'''
登录接口自动化测试
url:http://47.108.157.13:8090/user/login   POST
form-data {"username":"zhangsan","password":"123456"}
'''
import re

import pytest
from jsonschema import validate

from utils.request_util import host, Request
from utils.yaml_util import write_yaml


class TestLogin:
    url = host + "user/login"
    schema = {
      "type": "object",
      "required": ["code","errMsg","data"],
      "additionalProperties":False,
      "properties": {
        "code": {
          "type": "string"
        },
        "errMsg": {
          "type": "string"
        },
        "data": {
          "type": ["string","null"]
        }
      }
    }

    #异常登录
    @pytest.mark.parametrize("login",[
        #错误的账号和密码
        {
            "username": "zhangsan1",
            "password": "1234561",
            "errMsg": "用户不存在"
        },
        # 错误的账号，正确的密码
        {
            "username": "zhangsan1",
            "password": "123456",
            "errMsg": "用户不存在"
        },
        # 正确的账号，错误的密码
        {
            "username": "zhangsan",
            "password": "1234561",
            "errMsg": "密码错误"
        },
        # 不存在的账号
        {
            "username": "denglu",
            "password": "1234561",
            "errMsg": "用户不存在"
        },
        # 账号密码都为空
        {
            "username": " ",
            "password": " ",
            "errMsg": "用户不存在"
        },
    ])
    def test_login_fail(self, login):
        data = {
            "username":login["username"],
            "password":login["password"]
        }

        r = Request().post(url=self.url,data=data)

        validate(instance=r.json(), schema=self.schema)

        assert r.json()["code"] == "FAIL"
        assert r.json()["errMsg"] == login["errMsg"]


    #正常登录
    @pytest.mark.parametrize("login",[
         {
            "username":"zhangsan",
             "password":"123456",
        },
        {
            "username":"lisi",
            "password":"123456",
        }
    ])

    def test_login_success(self, login):
        data = {
            "username":login["username"],
            "password":login["password"]
        }

        r = Request().post(url=self.url,data=data)

        validate(instance=r.json(), schema=self.schema)

        #断言正常情况下是否成功
        assert r.json()["code"] == "SUCCESS"
        assert re.match('\S{100,}',r.json()['data'])


        #接口返回的data就是用户的登录凭证————作为其他接口的登录凭证
        token = {
            "user_token_header":r.json()['data']
        }
        write_yaml("data.yaml",token)
