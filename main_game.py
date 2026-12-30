import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator
import random
import time

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

correct = { 
    "кот": "cat", 
    "собака": "dog", 
    "яблоко": "apple", 
    "молоко": "milk", 
    "солнце": "sun", 
    "банан": "banana", 
    "школа": "school", 
    "друг": "friend", 
    "окно": "window", 
    "жёлтый": "yellow", 
    "технология": "technology", 
    "университет": "university", 
    "информация": "information", 
    "произношение": "pronunciation", 
    "воображение": "imagination" 
    }

def record():
    print("🎙️ Говори перевод... 🎙️")
    rec = sd.rec(int(5 * 44100), samplerate=44100, channels=1, dtype="int16")
    sd.wait()
    wav.write("voice.wav", 44100, rec)
    print("✅ Запись готова! Сейчас проверим...")

def recognize():
    r = sr.Recognizer()
    with sr.AudioFile("voice.wav") as src: audio = r.record(src)
    try:
        text = r.recognize_google(audio, language="en-US")
        print(f"🗣 Распознано: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Речь не удалось распознать. ❌")
        return None
    except sr.RequestError as e:
        print("🌐 Ошибка распознавания:", e)
        return None

print("🎮 Игра ПЕРЕВЕДИ СЛОВО 🎮")
time.sleep(1)
print("🎚️ Выбери уровень: 1 — easy, 2 — medium, 3 — hard")
time.sleep(2)
print("📌 Правила: будет 3 слова, скажите их перевод по-английски; хотя бы 1 верно — победа! НА произношение слов 5 секунд! 📌")
time.sleep(1) 

while True:
    choice = input("Твой выбор (1/2/3): ").strip()
    if choice == "1":
        level = "easy"
        break
    if choice == "2":
        level = "medium"
        break
    if choice == "3":
        level = "hard"
        break
    print("!!! Введи 1, 2 или 3 !!!!")


words = words_by_level[level].copy()
random.shuffle(words)

correct_dict = {                    # все переводы уже здесь — без запросов в сеть
    "кот": "cat", "собака": "dog", "яблоко": "apple", "молоко": "milk",
    "солнце": "sun", "банан": "banana", "школа": "school", "друг": "friend",
    "окно": "window", "жёлтый": "yellow", "технология": "technology",
    "университет": "university", "информация": "information",
    "произношение": "pronunciation", "воображение": "imagination"
}

score = 0
mistakes = 0
asked = [] #все запрош. слова

for _ in range(3):
    word_ru = random.choice(words_by_level[level])
    asked.append(word_ru)
    correct = correct_dict[word_ru]

    print("🎯 Слово:", word_ru.upper())
    print("⏰ У вас есть 5 секунд, чтобы сказать перевод!")
    record()
    recognized = recognize()

    if recognized is not None and correct in recognized.lower():
        score += 1
        print(f"✅ ВЕРНО! '{correct}' ⭐")
        time.sleep(1.5)
    else:
        mistakes += 1
        print(f"❌ Мимо! Правильный ответ: '{correct}'")
        time.sleep(1.5)
print("\n=====================")
if score > 0:
    print(f"🏆🏆🏆 ПОБЕДА! Угадано {score} из 3! (Ошибок: {mistakes}) Вы молодец, но есть куда стремиться!🏆🏆🏆")
else:
    print("💀💀💀 Game Over! Все 3 попытки мимо. Попробуйте еще!💀💀💀")

print("🔤 Правильные ответы:", end=" ")
for w in asked:
    print(correct_dict[w], end=" ")
