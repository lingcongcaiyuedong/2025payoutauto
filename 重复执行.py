import os
import time
import threading

# 配置参数
MAX_THREADS = 4  # 最大线程数限制
THREAD_INTERVAL = 4  # 线程启动间隔时间(秒)
TEST_COMMAND = "pytest tests2\\test_paypal\\test_paypal_processing.py -v"  # 测试命令
# TEST_COMMAND = "pytest tests2/test_ach/test_ach_processing.py -v"
# TEST_COMMAND = "pytest tests2/test_card/test_creditcard_processing.py -v"

# 线程计数器和锁
thread_counter = 0
counter_lock = threading.Lock()


def run_test():
    """执行测试的线程函数"""
    global thread_counter
    try:
        # 执行测试命令
        os.system(TEST_COMMAND)
    finally:
        # 测试完成后减少线程计数
        with counter_lock:
            thread_counter -= 1
            print(f"线程完成，当前活跃线程数: {thread_counter}")


def main():
    global thread_counter
    print(f"开始多线程测试，最大线程数: {MAX_THREADS}，启动间隔: {THREAD_INTERVAL}秒")

    while True:
        # 检查是否可以启动新线程
        with counter_lock:
            if thread_counter < MAX_THREADS:
                # 启动新线程
                thread = threading.Thread(target=run_test)
                thread.start()
                thread_counter += 1
                print(f"启动新线程，当前活跃线程数: {thread_counter}")
            else:
                print(f"已达到最大线程数 {MAX_THREADS}，等待线程释放...")

        # 等待指定时间后再尝试启动新线程
        time.sleep(THREAD_INTERVAL)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n程序被用户中断")
