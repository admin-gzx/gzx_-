import requests
import time
import json

# 定义主机和端口列表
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


def send_post_request(host, port, payload=None):
    """向指定的主机和端口发送包含JSON payload的POST请求"""
    try:
        # 构建URL
        url = f"http://{host}:{port}/queue"

        # 设置请求头，指定内容类型为JSON
        headers = {"Content-Type": "application/json"}

        # 发送POST请求，将JSON数据作为请求体
        response = requests.post(
            url,
            data=json.dumps(payload),  # 转换为JSON字符串
            headers=headers,
            timeout=10
        )

        # 检查响应状态
        if response.status_code == 200:
            print(f"成功向 {host}:{port} 发送清除请求，响应: {response.text}")
            return True
        else:
            print(f"向 {host}:{port} 发送请求失败，状态码: {response.status_code}，响应: {response.text}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"向 {host}:{port} 发送请求时发生错误: {str(e)}")
        return False


def main():
    # 要发送的JSON请求体
    payload = {"clear": True}  # 清除操作的指令

    # 记录成功和失败的数量
    success_count = 0
    fail_count = 0

    print(f"开始向 {len(MACHINE_HOST_PORT_ARRAY)} 个地址发送清除队列请求...")

    # 遍历列表并发送请求
    for machine in MACHINE_HOST_PORT_ARRAY:
        host = machine["host"]
        port = machine["port"]

        if send_post_request(host, port, payload):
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
