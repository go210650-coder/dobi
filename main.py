import os
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# 환경 변수에서 토큰을 가져오며, 없을 경우 기본 토큰 사용
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "8805509790:AAFD5iaEClTAEI2e2VwsbAFGabYYrp_EiSA")

# /start 명령어 응답
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("안녕하세요! 24시간 작동 중인 봇입니다. 🤖")

# 일반 메시지 메아리(Echo) 응답
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"받은 메시지: {update.message.text}")

if __name__ == '__main__':
    print("봇을 시작합니다...")
    app = ApplicationBuilder().token(TOKEN).build()
    
    # 핸들러 등록
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    
    print("봇이 정상 실행되었습니다. 메시지 수신 대기 중...")
    app.run_polling()
