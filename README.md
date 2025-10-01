# MT5 YouTube Trade Alert

Скрипт для анализа YouTube трансляции торговли в MT5.
При появлении новой сделки на экране – отправляется уведомление в Telegram.

## 🔧 Установка и запуск
1. Создать Telegram-бота через @BotFather и получить `BOT_TOKEN`.
2. Узнать свой `CHAT_ID`.
3. Сделать fork/clone этого репозитория.
4. На Render создать **Web Service** и указать этот репозиторий.
5. В переменные окружения Render добавить:
   - `BOT_TOKEN=...`
   - `CHAT_ID=...`
   - `YOUTUBE_URL=https://youtube.com/...`
