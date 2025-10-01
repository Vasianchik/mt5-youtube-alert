import cv2
import easyocr
import requests
import yt_dlp
import os

# Загружаем переменные окружения (Render их подставит)
BOT_TOKEN = os.getenv("8449255924:AAG8ZkJzdzjh5Oabx_zqoLQFH1_foIFAeuI")
CHAT_ID = os.getenv("2092804139")
YOUTUBE_URL = os.getenv("https://www.youtube.com/watch?v=bX4Zu6YziFg")

def send_telegram(msg: str):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    params = {"chat_id": CHAT_ID, "text": msg}
    try:
        requests.get(url, params=params, timeout=5)
    except Exception as e:
        print("Ошибка отправки в Telegram:", e)

def main():
    # Подключение к YouTube-потоку
    ydl_opts = {"format": "best", "quiet": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(YOUTUBE_URL, download=False)
        stream_url = info["url"]

    cap = cv2.VideoCapture(stream_url)
    reader = easyocr.Reader(["en", "ru"])  # распознаем и англ, и рус

    last_trades = []

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Проблема с потоком...")
            break

        # Вырезаем область (нужно подогнать под твой терминал на видео!)
        roi = frame[500:700, 50:900]

        results = reader.readtext(roi)
        trades = [r[1] for r in results]

        if trades != last_trades:
            new = set(trades) - set(last_trades)
            for t in new:
                msg = f"Новая сделка обнаружена: {t}"
                print(msg)
                send_telegram(msg)
            last_trades = trades

if __name__ == "__main__":
    main()
