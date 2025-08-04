import requests
import time
import json

# 定义主机和端口列表，注意URL中包含/api路径
MACHINE_HOST_PORT_ARRAY = [
    # {"host": "127.0.0.1", "port": 19100},
    # {"host": "127.0.0.1", "port": 19101},
    # {"host": "127.0.0.1", "port": 19102},
    # {"host": "127.0.0.1", "port": 19103},
    # {"host": "127.0.0.1", "port": 19104},
    # {"host": "127.0.0.1", "port": 19105},
    # {"host": "127.0.0.1", "port": 19106},
    # {"host": "xj-01.d.run", "port": 31377},
    # {"host": "xj-01.d.run", "port": 31573},
    # {"host": "xj-01.d.run", "port": 31271},
    # {"host": "xj-01.d.run", "port": 31450},
    # {"host": "xj-01.d.run", "port": 31402},
    # {"host": "xj-01.d.run", "port": 31208},
    # {"host": "xj-01.d.run", "port": 31303},
    # {"host": "xj-01.d.run", "port": 31461},
    # {"host": "xj-01.d.run", "port": 31275},
    # {"host": "xj-01.d.run", "port": 31500},
    # {"host": "xj-01.d.run", "port": 31638},
    # {"host": "xj-01.d.run", "port": 31556},
    # {"host": "xj-01.d.run", "port": 31605},
    # {"host": "xj-01.d.run", "port": 31269}
    {"host": "xj-01.d.run", "port": 31430},
    {"host": "xj-01.d.run", "port": 31217}
]


def send_interrupt_request(host, port, payload=None):
    """向指定的主机和端口的/api/interrupt路径发送POST请求，匹配浏览器请求格式"""
    try:
        # 构建完整URL，包含/api路径（根据截图中的Request URL）
        url = f"http://{host}:{port}/api/interrupt"

        # 设置请求头，匹配浏览器发送的请求头信息
        headers = {
            "Accept": "*/*",
            "Accept-Encoding": "gzip, deflate",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Cache-Control": "max-age=0",
            "Content-Type": "application/json",
            # 可以根据需要添加其他请求头
        }

        # 发送POST请求
        response = requests.post(
            url,
            data=json.dumps(payload) if payload else None,
            headers=headers,
            timeout=10,
            # 允许跨域请求携带凭证（根据响应头Access-Control-Allow-Credentials）
            allow_redirects=True
        )

        # 检查响应状态
        if response.status_code == 200:
            print(f"成功向 {host}:{port} 发送中断请求，响应状态: {response.status_code}")
            return True
        else:
            print(f"向 {host}:{port} 发送中断请求失败，状态码: {response.status_code}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"向 {host}:{port} 发送中断请求时发生错误: {str(e)}")
        return False


def main():
    # 要发送的请求体，可根据实际需求修改
    # 注意：根据截图，服务器可能不需要请求体，或需要特定格式
    payload = {}  # 可以根据实际需求添加内容，如{"action": "interrupt"}

    # 记录成功和失败的数量
    success_count = 0
    fail_count = 0

    print(f"开始向 {len(MACHINE_HOST_PORT_ARRAY)} 个地址发送中断请求...")

    # 遍历列表并发送请求
    for machine in MACHINE_HOST_PORT_ARRAY:
        host = machine["host"]
        port = machine["port"]

        print(f"正在发送到 {host}:{port}...")
        if send_interrupt_request(host, port, payload):
            success_count += 1
        else:
            fail_count += 1

        # 发送请求之间添加短暂延迟
        time.sleep(0.5)

    # 打印总结信息
    print("\n请求发送完成")
    print(f"成功: {success_count}")
    print(f"失败: {fail_count}")
    print(f"总请求数: {success_count + fail_count}")


if __name__ == "__main__":
    main()
