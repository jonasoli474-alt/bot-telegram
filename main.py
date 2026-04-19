import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TOKEN")

historico = []

def analisar():
    if len(historico) < 5:
        return "📊 Poucos dados ainda..."

    ultimos20 = historico[-20:]

    c = ultimos20.count("C")
    v = ultimos20.count("V")
    e = ultimos20.count("E")

    total = len(ultimos20)

    freq_c = c / total
    freq_v = v / total
    freq_e = e / total

    last = historico[-1]
    streak = 0

    for r in reversed(historico):
        if r == last:
            streak += 1
        else:
            break

    sugestao = "CASA" if freq_c > freq_v else "VISITANTE"

    if streak >= 4:
        sugestao = "⚠️ POSSÍVEL QUEBRA"

    return f"""
📊 ANÁLISE

Últimos: {historico[-5:]}

Streak: {streak}

C: {round(freq_c*100)}%
V: {round(freq_v*100)}%
E: {round(freq_e*100)}%

👉 Sugestão: {sugestao}
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot online! Envie C, V ou E.")

async def receber(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.upper()

    if msg in ["C", "V", "E"]:
        historico.append(msg)
        await update.message.reply_text(f"Registrado: {msg}\n\n{analisar()}")
    else:
        await update.message.reply_text("Envie apenas C, V ou E.")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receber))

app.run_polling()
