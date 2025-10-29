"""
Redução de Ruído de Áudio usando FFT
Filtro Passa-Baixa para remover ruídos agudos
"""

import numpy as np
import librosa
import soundfile as sf
import matplotlib.pyplot as plt
from scipy import signal


class AudioNoiseReducer:
    def __init__(self, sample_rate=22050):
        self.sample_rate = sample_rate
        self.audio_data = None
        self.filtered_audio = None
        
    def load_audio(self, file_path):
        """Carrega arquivo de áudio"""
        print(f"Carregando áudio: {file_path}")
        self.audio_data, self.sample_rate = librosa.load(file_path, sr=self.sample_rate)
        print(f"Sample rate: {self.sample_rate} Hz")
        print(f"Duração: {len(self.audio_data) / self.sample_rate:.2f} segundos")
        return self.audio_data
    
    def analyze_spectrum(self, audio_data=None):
        """Analisa o espectro de frequências usando FFT"""
        if audio_data is None:
            audio_data = self.audio_data
            
        # Aplicar FFT
        fft_data = np.fft.fft(audio_data)
        freqs = np.fft.fftfreq(len(audio_data), 1/self.sample_rate)
        
        # Magnitude do espectro (só metade positiva)
        magnitude = np.abs(fft_data[:len(fft_data)//2])
        freqs_positive = freqs[:len(freqs)//2]
        
        return freqs_positive, magnitude, fft_data
    
    def lowpass_filter(self, cutoff_freq=4000):
        """
        Aplica filtro passa-baixa usando FFT
        
        Parameters:
        cutoff_freq: Frequência de corte em Hz (padrão: 4000 Hz)
        """
        if self.audio_data is None:
            raise ValueError("Carregue um áudio primeiro!")
            
        print(f"Aplicando filtro passa-baixa com corte em {cutoff_freq} Hz")
        
        # Obter FFT
        freqs, magnitude, fft_data = self.analyze_spectrum()
        
        # Criar máscara do filtro
        filter_mask = np.ones(len(fft_data))
        
        # Frequências correspondentes para todo o espectro
        all_freqs = np.fft.fftfreq(len(self.audio_data), 1/self.sample_rate)
        
        # Zerar frequências acima do cutoff
        filter_mask[np.abs(all_freqs) > cutoff_freq] = 0
        
        # Aplicar filtro
        filtered_fft = fft_data * filter_mask
        
        # Transformada inversa
        self.filtered_audio = np.real(np.fft.ifft(filtered_fft))
        
        print("Filtro aplicado com sucesso!")
        return self.filtered_audio
    
    def save_audio(self, output_path, audio_data=None):
        """Salva áudio filtrado"""
        if audio_data is None:
            audio_data = self.filtered_audio
            
        if audio_data is None:
            raise ValueError("Nenhum áudio para salvar!")
            
        sf.write(output_path, audio_data, self.sample_rate)
        print(f"Áudio salvo em: {output_path}")
    
    def plot_comparison(self, cutoff_freq=None):
        """Plota comparação antes/depois do filtro"""
        if self.audio_data is None or self.filtered_audio is None:
            raise ValueError("Carregue e filtre o áudio primeiro!")
            
        # Análise espectral
        freqs_orig, mag_orig, _ = self.analyze_spectrum(self.audio_data)
        freqs_filt, mag_filt, _ = self.analyze_spectrum(self.filtered_audio)
        
        # Criar plots
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Sinal original no tempo
        time_orig = np.linspace(0, len(self.audio_data)/self.sample_rate, len(self.audio_data))
        axes[0,0].plot(time_orig, self.audio_data)
        axes[0,0].set_title('Áudio Original - Domínio do Tempo')
        axes[0,0].set_xlabel('Tempo (s)')
        axes[0,0].set_ylabel('Amplitude')
        
        # Espectro original
        axes[0,1].plot(freqs_orig, 20*np.log10(mag_orig + 1e-10))
        axes[0,1].set_title('Espectro Original')
        axes[0,1].set_xlabel('Frequência (Hz)')
        axes[0,1].set_ylabel('Magnitude (dB)')
        axes[0,1].set_xlim(0, self.sample_rate//2)
        if cutoff_freq:
            axes[0,1].axvline(cutoff_freq, color='red', linestyle='--', label=f'Corte: {cutoff_freq} Hz')
            axes[0,1].legend()
        
        # Sinal filtrado no tempo
        time_filt = np.linspace(0, len(self.filtered_audio)/self.sample_rate, len(self.filtered_audio))
        axes[1,0].plot(time_filt, self.filtered_audio)
        axes[1,0].set_title('Áudio Filtrado - Domínio do Tempo')
        axes[1,0].set_xlabel('Tempo (s)')
        axes[1,0].set_ylabel('Amplitude')
        
        # Espectro filtrado
        axes[1,1].plot(freqs_filt, 20*np.log10(mag_filt + 1e-10))
        axes[1,1].set_title('Espectro Filtrado')
        axes[1,1].set_xlabel('Frequência (Hz)')
        axes[1,1].set_ylabel('Magnitude (dB)')
        axes[1,1].set_xlim(0, self.sample_rate//2)
        if cutoff_freq:
            axes[1,1].axvline(cutoff_freq, color='red', linestyle='--', label=f'Corte: {cutoff_freq} Hz')
            axes[1,1].legend()
        
        plt.tight_layout()
        plt.show()


def main():
    """Exemplo de uso"""
    # Criar o redutor de ruído
    reducer = AudioNoiseReducer()
    
    # Exemplo de uso com testealex.wav
    
    # Carregar áudio
    audio_file = "testealex.wav"
    reducer.load_audio(audio_file)
    
    # Aplicar filtro passa-baixa (corte em 6000 Hz)
    reducer.lowpass_filter(cutoff_freq=6000)
    
    # Salvar resultado
    reducer.save_audio("testealex_filtrado.wav")
    
    # Visualizar resultados
    reducer.plot_comparison(cutoff_freq=6000)
    
    print("AudioNoiseReducer criado!")
    print("Para usar:")
    print("1. Coloque um arquivo de áudio na pasta")
    print("2. Descomente o código no main()")
    print("3. Execute: python noise_reduction.py")


if __name__ == "__main__":
    main()
