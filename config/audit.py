import time

import requests
import allure
import json

def send_audit_request(orderid,disable_proxy=True):
    # 请求URL
    time.sleep(12)
    url = "https://api-payout-test.xtgpay.com/server-admin/payout/mgt/v1.0/withdraw_order/audit/batch"
    # print(order_id)
    # 请求头
    headers = {
        'accept': 'application/json, text/plain, */*',
        'accept-language': 'zh-CN,zh;q=0.9',
        'authorization': 'Bearer eyJhbGciOiJIUzUxMiJ9.eyJsb2dpbl91c2VyX2tleSI6IjM3MGVmM2MyLWY2YjQtNDZlNy1iNmZkLTQ3ZGQ5YzUyN2I0NyJ9.7AqJeN4eSLacf6yYcziU98bUL7igWjjomMoI7Oe2VC6aiDpQWFjjP4TBY2DZ64--Kr6WnpclPZ7RpWO7Ta9tuA',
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
    # 直接运行脚本获取H5 URL
    # 设置一个测试用的备用URL
    test_fallback_url = "https://example.com/test-h5-page"
    url = send_audit_request(orderid='T2_1_lpJSeuPWnJb',disable_proxy=True)
    # print(f"最终获取的URL: {url}")