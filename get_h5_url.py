# 获取H5 URL脚本
import requests
import json
import time
import os
from datetime import datetime

now = datetime.now()
now.strftime("%m%d%H%M%S")
userid = now.strftime("%m%d%H%M%S")

def get_h5_url(disable_proxy=True, max_retries=3, fallback_url=None):
    now = datetime.now()
    now.strftime("%m%d%H%M%S")
    userid = now.strftime("%m%d%H%M%S")
    print(userid)
    """
    调用API获取H5 URL，支持禁用代理和重试机制

    Args:
        disable_proxy: 是否禁用代理，默认为True
        max_retries: 最大重试次数，默认为3次
        fallback_url: 备用URL，当API请求失败时使用

    Returns:
        str: H5 URL字符串，如果获取失败且没有备用URL则返回None
    """
    # 接口URL
    url = "https://api-payout-test.xtgpay.com/payout-apis/payout/v3.0/h5session/created"

    # 请求头
    headers = {
        "Content-Type": "application/json"
    }

    # 请求数据
    payload = {
        "accountV2": {
            "birthday": "1984-03-29",
            "createTime": 1466665345544,
            "email": "ttweefgrr2323ad@qq.com",
            "firstName": "human",
            "lastName": "qukua",
            "phone": "18124765678",
            "role": "PRIVATE",
            "userId": userid,
            "vipLevel": 2
        },
        "balanceAmount": 100000.3350,
        "bonusAmount": 123.3250,
        "bonusDeducted": False,
        "bonusName": "bonus",
        "connectionV2": {
            "city": "beijin",
            "country": "US",
            "deviceId": "deviceId54343112321323",
            "idfa": "idfa423213213321",
            "ip": "44.199.97.155",
            "mediaSource": "买量来源",
            "mobileAppVersion": "1.1.1",
            "mobileDeviceBrand": "2.2.2",
            "os": "ios",
            "smId": "smId12332112314123",
            "state": "BJ",
            "userAgent": "Duis proident adipisicing sed",
            "uuid": "uuiduuiduuid123321321444",
            "zipCode": "12345"
        },
        "currency": "USD",
        "preload": False,
        "productId": 9021,
        "refundRate": 0.1,
        "language": "en",
        "minAmount": 1,
        "appExchangeRate": 1
    }

    # 设置代理选项
    proxies = None
    if disable_proxy:
        proxies = {
            'http': None,
            'https': None
        }

    # 重试机制
    retry_count = 0
    while retry_count < max_retries:
        try:
            # 发送请求
            print(f"正在发送请求获取H5 URL... (尝试 {retry_count + 1}/{max_retries})")
            response = requests.post(url, headers=headers, json=payload, proxies=proxies, timeout=30)

            # 检查响应状态码
            if response.status_code != 200:
                print(f"请求失败，状态码: {response.status_code}")
                print(f"响应内容: {response.text}")
                retry_count += 1
                if retry_count < max_retries:
                    print(f"将在2秒后重试...")
                    time.sleep(2)
                    continue
                break

            # 解析响应JSON
            response_json = response.json()
            print("API响应:")
            print(json.dumps(response_json, ensure_ascii=False, indent=2))

            # 提取h5Url
            if 'data' in response_json and 'h5Url' in response_json['data']:
                h5_url = response_json['data']['h5Url']
                print(f"\n成功获取H5 URL: {h5_url}")
                return h5_url
            else:
                print("响应中未找到h5Url")
                retry_count += 1
                if retry_count < max_retries:
                    print(f"将在2秒后重试...")
                    time.sleep(2)
                    continue
                break

        except Exception as e:
            print(f"请求发生异常: {e}")
            retry_count += 1
            if retry_count < max_retries:
                print(f"将在2秒后重试...")
                time.sleep(2)
                continue
            break

    # 如果所有尝试都失败，使用备用URL
    if fallback_url:
        print(f"所有API请求尝试失败，使用备用URL: {fallback_url}")
        return fallback_url

    # 尝试从环境变量获取备用URL
    env_fallback_url = os.environ.get('H5_FALLBACK_URL')
    if env_fallback_url:
        print(f"所有API请求尝试失败，使用环境变量中的备用URL: {env_fallback_url}")
        return env_fallback_url

    print("无法获取H5 URL，所有尝试均失败")
    return None


def get_h5_url1(disable_proxy=True, max_retries=3, fallback_url=None):
    now = datetime.now()
    now.strftime("%m%d%H%M")
    userid = now.strftime("%m%d%H%M")
    print(userid)
    """
    调用API获取H5 URL，支持禁用代理和重试机制

    Args:
        disable_proxy: 是否禁用代理，默认为True
        max_retries: 最大重试次数，默认为3次
        fallback_url: 备用URL，当API请求失败时使用

    Returns:
        str: H5 URL字符串，如果获取失败且没有备用URL则返回None
    """
    # 接口URL
    url = "https://api-payout-test.xtgpay.com/payout-apis/payout/v3.0/h5session/created"

    # 请求头
    headers = {
        "Content-Type": "application/json"
    }

    # 请求数据
    payload = {
        "accountV2": {
            "birthday": "1984-03-29",
            "createTime": 1466665345544,
            "email": "thissadsadsad@qq.com",
            "firstName": "human",
            "lastName": "qukua",
            "phone": "18124086678",
            "role": "PRIVATE",
            "userId": userid,
            "vipLevel": 2
        },
        "balanceAmount": 1000.3350,
        "bonusAmount": 123.3250,
        "bonusDeducted": False,
        "bonusName": "bonus",
        "connectionV2": {
            "city": "beijin",
            "country": "FR",
            "deviceId": "thisisdeviceid02",
            "idfa": "asdfafas1asfasfidfa",
            "ip": "44.199.97.149",
            "mediaSource": "fb",
            "mobileAppVersion": "1.1.1",
            "mobileDeviceBrand": "2.2.2",
            "os": "ios",
            "smId": "asddggsaddfsadasdsd1",
            "state": "BJ",
            "userAgent": "Duis proident adipisicing sed",
            "uuid": "asdasdfasdfafeasfw03",
            "zipCode": "12345"
        },
        "currency": "EUR",
        "preload": False,
        "productId": 9021,
        "refundRate": 0.1,
        "language": "en",
        "minAmount": 1,
        "appExchangeRate": 1
    }

    # 设置代理选项
    proxies = None
    if disable_proxy:
        proxies = {
            'http': None,
            'https': None
        }

    # 重试机制
    retry_count = 0
    while retry_count < max_retries:
        try:
            # 发送请求
            print(f"正在发送请求获取H5 URL... (尝试 {retry_count + 1}/{max_retries})")
            response = requests.post(url, headers=headers, json=payload, proxies=proxies, timeout=30)

            # 检查响应状态码
            if response.status_code != 200:
                print(f"请求失败，状态码: {response.status_code}")
                print(f"响应内容: {response.text}")
                retry_count += 1
                if retry_count < max_retries:
                    print(f"将在2秒后重试...")
                    time.sleep(2)
                    continue
                break

            # 解析响应JSON
            response_json = response.json()
            print("API响应:")
            print(json.dumps(response_json, ensure_ascii=False, indent=2))

            # 提取h5Url
            if 'data' in response_json and 'h5Url' in response_json['data']:
                h5_url = response_json['data']['h5Url']
                print(f"\n成功获取H5 URL: {h5_url}")
                return h5_url
            else:
                print("响应中未找到h5Url")
                retry_count += 1
                if retry_count < max_retries:
                    print(f"将在2秒后重试...")
                    time.sleep(2)
                    continue
                break

        except Exception as e:
            print(f"请求发生异常: {e}")
            retry_count += 1
            if retry_count < max_retries:
                print(f"将在2秒后重试...")
                time.sleep(2)
                continue
            break

    # 如果所有尝试都失败，使用备用URL
    if fallback_url:
        print(f"所有API请求尝试失败，使用备用URL: {fallback_url}")
        return fallback_url

    # 尝试从环境变量获取备用URL
    env_fallback_url = os.environ.get('H5_FALLBACK_URL')
    if env_fallback_url:
        print(f"所有API请求尝试失败，使用环境变量中的备用URL: {env_fallback_url}")
        return env_fallback_url

    print("无法获取H5 URL，所有尝试均失败")
    return None


if __name__ == "__main__":
    # 直接运行脚本获取H5 URL
    # 设置一个测试用的备用URL
    test_fallback_url = "https://example.com/test-h5-page"
    url = get_h5_url(disable_proxy=True, max_retries=2, fallback_url=test_fallback_url)
    print(f"最终获取的URL: {url}")