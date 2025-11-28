import time

import requests
import allure
import json

def get_audit_token(orderid):
    """
    获取审核系统的认证令牌
    
    Args:
        orderid: 订单ID，用于日志记录
        
    Returns:
        str: 认证令牌，用于后续审核请求的authorization头
    """
    # 请求URL
    url = "https://test-payout-admin.xtgpay.com/login"
    
    # 请求头
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'zh-CN,zh;q=0.9',
        'content-type': 'application/json;charset=UTF-8',
        'istoken': 'false',
        'origin': 'https://xtg-payout-test.xtgpay.com',
        'priority': 'u=1, i',
        'referer': 'https://xtg-payout-test.xtgpay.com/',
        'repeatsubmit': 'false',
        'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36'
    }
    
    # 请求数据
    data = {
        "username": "cailingcong",
        "password": "123456"
    }
    
    try:
        # 发送POST请求
        response = requests.post(url, headers=headers, json=data, timeout=30)
        
        # 记录请求和响应信息
        allure.attach(
            json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'),
            name="登录请求数据",
            attachment_type=allure.attachment_type.JSON
        )
        
        allure.attach(
            f"状态码: {response.status_code}\n响应内容: {response.text}".encode('utf-8'),
            name="登录响应结果",
            attachment_type=allure.attachment_type.TEXT
        )
        
        # 解析响应获取token
        response_json = response.json()
        if response.status_code == 200 and 'token' in response_json:
            token = response_json['token']
            print(f"成功获取token: {token[:10]}...")
            return token
        else:
            print(f"获取token失败: {response.status_code}, {response.text}")
            return None
    except Exception as e:
        print(f"获取token异常: {str(e)}")
        return None


def send_audit_request(orderid, disable_proxy=True):
    """
    发送审核请求
    
    Args:
        orderid: 订单ID
        disable_proxy: 是否禁用代理，默认为True
        
    Returns:
        requests.Response: 审核请求的响应对象
    """
    # 获取认证token
    token = get_audit_token(orderid)
    if not token:
        print("获取token失败，无法进行审核操作")
        return None
        
    # 等待一段时间再发送审核请求
    time.sleep(12)
    
    # 请求URL
    url = "https://api-payout-test.xtgpay.com/server-admin/payout/mgt/v1.0/withdraw_order/audit/batch"
    
    # 请求头，使用获取到的token
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'zh-CN,zh;q=0.9',
        'authorization': f'Bearer {token}',  # 使用动态获取的token
        'cache-control': 'no-cache',
        'content-type': 'application/json;charset=UTF-8',
        'origin': 'https://xtg-payout-test.xtgpay.com',
        'pragma': 'no-cache',
        'priority': 'u=1, i',
        'referer': 'https://xtg-payout-test.xtgpay.com/',
        'sec-ch-ua': '"Chromium";v="136", "Google Chrome";v="136", "Not.A/Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"macOS"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-site',
        'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36'
    }

    # 请求数据，使用获取到的order_id替换
    data = {
        "orderIds": [orderid],
        "msg": "123",
        "auditResultType": "ALLOW"
    }
    proxies = None
    if disable_proxy:
        proxies = {
            'http': None,
            'https': None
        }

    # 发送POST请求
    response = requests.post(url, headers=headers, json=data, proxies=proxies, timeout=30)
    # response = requests.post(url, headers=headers, json=data)
    print("获取结果")
    # 记录请求和响应信息
    allure.attach(
        json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'),
        name="审核请求数据",
        attachment_type=allure.attachment_type.JSON
    )

    allure.attach(
        f"状态码: {response.status_code}\n响应内容: {response.text}".encode('utf-8'),
        name="审核响应结果",
        attachment_type=allure.attachment_type.TEXT
    )

    print(f"审核请求状态码: {response.status_code}")
    print(f"审核响应内容: {response.text}")






if __name__ == "__main__":
    # 测试订单ID
    test_order_id = 'T2_1_lpJSeuPWnJb'
    
    # 发送审核请求
    print(f"开始处理订单: {test_order_id}")
    response = send_audit_request(orderid=test_order_id, disable_proxy=True)
    
    if response:
        print(f"审核请求完成，状态码: {response.status_code}")
    else:
        print("审核请求失败")