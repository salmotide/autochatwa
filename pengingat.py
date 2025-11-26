import os
import time
import schedule
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Folder untuk menyimpan session login
SESSION_FOLDER = "wa_session"

# Nomor tujuan utama
NOMOR_UTAMA = "628988171929"

# List untuk broadcast
NOMOR_BANYAK = [
    "628988171929",
    # Tambah nomor lain kalau mau
]

# ----------------- SETUP DRIVER -----------------
def init_driver(headless=False):
    options = Options()
    options.add_argument(f"--user-data-dir={SESSION_FOLDER}")
    options.add_argument("--profile-directory=Default")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    if headless:
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
    return driver


# ----------------- KIRIM PESAN -----------------
def kirim_pesan(nomor, teks):
    try:
        driver = init_driver()

        driver.get(f"https://web.whatsapp.com/send?phone={nomor}&text={teks}")
        time.sleep(10)

        btn = driver.find_element(By.XPATH, '//span[@data-icon="send"]')
        btn.click()

        print("[✓] Pesan terkirim ke", nomor)
        time.sleep(3)
        driver.quit()
    except Exception as e:
        print("[ERROR] Gagal kirim pesan:", e)


# ----------------- KIRIM GAMBAR -----------------
def kirim_gambar(nomor, path_gambar, caption=""):
    try:
        driver = init_driver()

        driver.get(f"https://web.whatsapp.com/send?phone={nomor}")
        time.sleep(10)

        attach = driver.find_element(By.CSS_SELECTOR, "span[data-icon='clip']")
        attach.click()
        time.sleep(2)

        file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
        file_input.send_keys(os.path.abspath(path_gambar))

        time.sleep(3)

        if caption.strip() != "":
            caption_box = driver.find_element(By.XPATH, '//div[@title="Type a message"]')
            caption_box.send_keys(caption)

        send_btn = driver.find_element(By.XPATH, '//span[@data-icon="send"]')
        send_btn.click()

        print("[✓] Gambar terkirim ke", nomor)
        time.sleep(3)
        driver.quit()
    except Exception as e:
        print("[ERROR] Gagal kirim gambar:", e)


# ----------------- KIRIM VOICE NOTE -----------------
def kirim_voice(nomor, path_voice):
    try:
        driver = init_driver()

        driver.get(f"https://web.whatsapp.com/send?phone={nomor}")
        time.sleep(10)

        attach = driver.find_element(By.CSS_SELECTOR, "span[data-icon='clip']")
        attach.click()
        time.sleep(2)

        file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
        file_input.send_keys(os.path.abspath(path_voice))

        time.sleep(5)

        send_btn = driver.find_element(By.XPATH, '//span[@data-icon="send"]')
        send_btn.click()

        print("[✓] Voice note terkirim ke", nomor)
        time.sleep(3)
        driver.quit()
    except Exception as e:
        print("[ERROR] Gagal kirim voice note:", e)


# ----------------- AUTO REPLY -----------------
def auto_reply():
    driver = init_driver()

    driver.get("https://web.whatsapp.com")
    print("[AUTO REPLY] Menunggu chat masuk...")

    last_text = ""

    while True:
        try:
            pesan_masuk = driver.find_elements(By.CSS_SELECTOR, "div._21Ahp span.selectable-text")

            if pesan_masuk:
                teks = pesan_masuk[-1].text

                if teks != last_text:
                    last_text = teks
                    print("[Chat Baru] →", teks)

                    # Contoh aturan auto-reply
                    if "obat" in teks.lower():
                        balasan = "Jangan lupa minum obat ya! 😊"
                    else:
                        balasan = "Halo! Bot aktif. Ada yang bisa dibantu?"

                    input_box = driver.find_element(By.XPATH, '//div[@title="Type a message"]')
                    input_box.send_keys(balasan)

                    send_btn = driver.find_element(By.XPATH, '//span[@data-icon="send"]')
                    send_btn.click()

        except:
            pass

        time.sleep(2)


# ----------------- JADWAL -----------------

def pengingat_obat_pagi():
    kirim_pesan(NOMOR_UTAMA, "Ingat minum obat pagi (06:00)!")

def pengingat_obat_siang():
    kirim_pesan(NOMOR_UTAMA, "Waktunya minum obat siang (14:00)!")

def pengingat_obat_malam():
    kirim_pesan(NOMOR_UTAMA, "Jangan lupa minum obat malam (22:00)!")

# Jadwal utama
schedule.every().day.at("06:00").do(pengingat_obat_pagi)
schedule.every().day.at("14:00").do(pengingat_obat_siang)
schedule.every().day.at("22:00").do(pengingat_obat_malam)

print("===== BOT SUPER WHATSAPP AKTIF =====")
print("Scan QR sekali saja di browser yang muncul.")

while True:
    schedule.run_pending()
    time.sleep(1)
