"""
Exemplo prático de uso do AudioNoiseReducer
Gera um sinal de teste com ruído e aplica o filtro
"""

import numpy as np
import matplotlib.pyplot as plt
from noise_reduction import AudioNoiseReducer


def generate_test_signal(duration=3, sample_rate=22050):
    """
    Gera um sinal de teste com:
    - Tom fundamental em 440 Hz (Lá)
    - Harmônicos em 880 Hz e 1320 Hz
    - Ruído agudo em 8000 Hz e 12000 Hz
    """
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    # Sinal musical (graves/médios)
    signal_clean = (
        0.5 * np.sin(2 * np.pi * 440 * t) +      # Fundamental
        0.3 * np.sin(2 * np.pi * 880 * t) +      # Harmônico 2
        0.2 * np.sin(2 * np.pi * 1320 * t)       # Harmônico 3
    )
    
    # Ruído agudo (simula chiado, interferência)
    noise_high = (
        0.4 * np.sin(2 * np.pi * 8000 * t) +     # Ruído agudo 1
        0.3 * np.sin(2 * np.pi * 12000 * t) +    # Ruído agudo 2
        0.1 * np.random.normal(0, 0.1, len(t))   # Ruído branco
    )
    
    # Sinal final = música + ruído
    signal_noisy = signal_clean + noise_high
    
    return signal_noisy, signal_clean, sample_rate


def demo_lowpass_filter():
    """Demonstração do filtro passa-baixa"""
    print("🎵 Demonstração do Filtro Passa-Baixa")
    print("=" * 50)
    
    # Gerar sinal de teste
    print("1. Gerando sinal de teste...")
    noisy_signal, clean_signal, sr = generate_test_signal()
    
    # Criar redutor
    reducer = AudioNoiseReducer(sample_rate=sr)
    reducer.audio_data = noisy_signal
    
    # Salvar áudio com ruído
    reducer.save_audio("teste_com_ruido.wav", noisy_signal)
    print("   Áudio com ruído salvo: teste_com_ruido.wav")
    
    # Salvar áudio limpo original (referência)
    reducer.save_audio("teste_limpo_original.wav", clean_signal)
    print("   Áudio limpo original salvo: teste_limpo_original.wav")
    
    # Aplicar filtro passa-baixa
    print("\n2. Aplicando filtro passa-baixa...")
    cutoff_frequency = 5000  # Hz
    filtered_signal = reducer.lowpass_filter(cutoff_freq=cutoff_frequency)
    
    # Salvar resultado
    reducer.save_audio("teste_filtrado.wav")
    print("   Áudio filtrado salvo: teste_filtrado.wav")
    
    # Mostrar análise
    print(f"\n3. Análise do resultado:")
    print(f"   Frequência de corte: {cutoff_frequency} Hz")
    print(f"   Ruídos removidos: 8000 Hz e 12000 Hz")
    print(f"   Sinais preservados: 440 Hz, 880 Hz, 1320 Hz")
    
    # Plotar comparação
    print("\n4. Gerando visualizações...")
    reducer.plot_comparison(cutoff_freq=cutoff_frequency)
    
    print("\n✅ Demonstração concluída!")
    print("📁 Arquivos gerados:")
    print("   - teste_com_ruido.wav (original com ruído)")
    print("   - teste_limpo_original.wav (referência sem ruído)")
    print("   - teste_filtrado.wav (resultado do filtro)")


if __name__ == "__main__":
    demo_lowpass_filter()
