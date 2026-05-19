import pyttsx3
import PyPDF2

book = open("TOEIC2025.pdf","rb")
pdfReader = PyPDF2.PdfReader(book)

pages = len(pdfReader.pages)
print(f"PDF có {pages} trang")

bot = pyttsx3.init()
voices = bot.getProperty('voices')

page = pdfReader.pages[3]
text = page.extract_text()
bot.setProperty('voice',voices[1].id)
bot.say(text)
bot.runAndWait()

bot.close()