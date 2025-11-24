import time
import threading


def fazer_requisicao_web():
    print("fazendo requisicao web...")
    time.sleep(4)
    print("terminei a requisicao")

thread_1 = threading.Thread(target=fazer_requisicao_web())
thread_1.start()

thread_2 = threading.Thread(target=fazer_requisicao_web())
thread_2.start()

thread_3 = threading.Thread(target=fazer_requisicao_web())
thread_3.start()

thread_4 = threading.Thread(target=fazer_requisicao_web())
thread_4.start()

thread_5 = threading.Thread(target=fazer_requisicao_web())
thread_5.start()


