import sounddevice as sd
import scipy.io.wavfile as wav

DURATION = 4  
SAMPLE_RATE = 44100
ARQUIVO_AUDIO = "output.wav"

print("🎙️ Dispositivos de áudio disponíveis:")
print(sd.query_devices())

# Descomente a linha abaixo e coloque o ID do seu microfone se o padrão falhar
# sd.default.device = 1  

try:
    print("\n🔴 Gravando em 3, 2, 1... FALE AGORA!")
    sd.default.device = 12
    recording = sd.rec(
        int(DURATION * SAMPLE_RATE), 
        samplerate=SAMPLE_RATE,       
        channels=2, # Tente mudar para 2 se o seu microfone for estéreo                  
        dtype="int16"                 
    )
    sd.wait() 
    wav.write(ARQUIVO_AUDIO, SAMPLE_RATE, recording)
    print("✅ Gravação concluída e salva como 'output.wav'.")
    
except Exception as e:
    print(f"❌ Erro ao tentar gravar: {e}")