import ctypes, time
user32 = ctypes.windll.user32
def run():
    prev={}
    while True:
        for vk in range(0x30, 0x5B):
            s=user32.GetAsyncKeyState(vk)
            if s & 0x8000 and not prev.get(vk,0)&0x8000:
                print(vk)
            prev[vk]=s
        time.sleep(0.01)
run()
