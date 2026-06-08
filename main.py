import os
import sys
import time
import random
import sounddevice as sd
print(sd.query_devices())
import scipy.io.wavfile as wav
import speech_recognition as sr
from deep_translator import GoogleTranslator


# 1. Configurações Globais
DURATION = 4  # segundos de gravação
SAMPLE_RATE = 44100
ARQUIVO_AUDIO = "output.wav"

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    sd.default.device = 12 # 12

    limpar_tela()
    print("==================================================")
    print("  🎙️  W E L C O M E   T O   S P E A K   R I G H T  🎙️")
    print("==================================================")
    
    # 2. Configurando o Motor de Reconhecimento e Tradução
    recognizer = sr.Recognizer()
    translator = GoogleTranslator(source='en', target='pt') # Invertido: traduz do EN para o PT para mostrar ao usuário

    # Dicionário de Níveis
    niveis = {
        "1": {"nome": "Fácil", "palavras": ["apple", "dog", "water", "sun"]},
        "2": {"nome": "Médio", "palavras": ["library", "friendship", "journey", "mountain"]},
        "3": {"nome": "Difícil", "palavras": ["unbelievable", "knowledge", "environment", "successful"]}
    }

    print("\nEscolha o nível de dificuldade:")
    print("[1] Fácil  🌱\n[2] Médio  🔥\n[3] Difícil 🐉")
    
    escolha = input("\nDigite o número do nível: ")
    while escolha not in niveis:
        escolha = input("Escolha inválida. Digite 1, 2 ou 3: ")

    palavras_jogo = niveis[escolha]["palavras"]
    random.shuffle(palavras_jogo)

    pontuacao = 0
    vidas = 3

    print(f"\n🚀 Iniciando no nível {niveis[escolha]['nome']}! Você tem {vidas} vidas.")
    time.sleep(2)

    # 3. Loop Principal do Jogo
    for palavra_ingles in palavras_jogo:
        if vidas == 0:
            break

        limpar_tela()
        print(f"❤️ Vidas: {'❤️ ' * vidas} | 🏆 Pontos: {pontuacao}")
        print("-" * 50)

        # Traduz a palavra inglesa para mostrar ao usuário
        palavra_pt = translator.translate(palavra_ingles).upper()

        print(f"\n🗣️  Como se diz a palavra abaixo em inglês?")
        print(f"👉  {palavra_pt}  👈")
        input("\nPressione ENTER quando estiver pronto para falar...")

        # Capturando a voz do usuário (Sua base exata)
        print("\n🔴 GRAVANDO... (Fale em inglês agora!)")
        recording = sd.rec(
            int(DURATION * SAMPLE_RATE), 
            samplerate=SAMPLE_RATE,       
            channels=1,                   
            dtype="int16"                 
        )
        sd.wait() 
        wav.write(ARQUIVO_AUDIO, SAMPLE_RATE, recording)
        print("✅ Gravação concluída, estou reconhecendo...")

        # 4. Executando a Transcrição
        texto_falado = ""
        try:
            with sr.AudioFile(ARQUIVO_AUDIO) as source:
                audio = recognizer.record(source)
            # Reconhecendo em INGLÊS
            texto_falado = recognizer.recognize_google(audio, language="en-US").lower()
            print(f"📝 Você disse: '{texto_falado}'")

        except sr.UnknownValueError:
            print("❌ A fala não pôde ser reconhecida.")
        except sr.RequestError as e:
            print(f"⚠️ Erro de conexão com o serviço: {e}")

        # 5. Lógica de Pontuação e Comparação
        if texto_falado == palavra_ingles:
            pontuacao += 15
            print("\n✅ PERFECT! Resposta correta!")
        else:
            vidas -= 1
            print(f"\n❌ Ops! A pronúncia correta era: '{palavra_ingles}'.")
        
        time.sleep(3.5)
# 6. Tela Final
    limpar_tela()
    print("==================================================")
    print("                 G A M E   O V E R                ")
    print("==================================================")
    print(f"🏅 Sua pontuação final: {pontuacao} pontos")
    
    if os.path.exists(ARQUIVO_AUDIO):
        os.remove(ARQUIVO_AUDIO)

if __name__ == "__main__":
    main()