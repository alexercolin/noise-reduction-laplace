# Redução de Ruído de Áudio com FFT

Projeto simples para redução de ruído em áudio usando **Fast Fourier Transform (FFT)** e filtros passa-baixa.

## 🎯 Objetivo

Remover ruídos agudos (altas frequências) de arquivos de áudio, preservando o conteúdo musical principal.

## 🚀 Como Usar

### 1. Instalação

```bash
pip install -r requirements.txt
```

### 2. Teste Rápido (Sinal Sintético)

```bash
python example.py
```

Este comando:

- Gera um sinal de teste com música (440Hz, 880Hz, 1320Hz) + ruído agudo (8000Hz, 12000Hz)
- Aplica filtro passa-baixa com corte em 5000Hz
- Salva 3 arquivos: original, limpo, filtrado
- Mostra visualizações comparativas

### 3. Usar com Seu Próprio Áudio

```python
from noise_reduction import AudioNoiseReducer

# Criar redutor
reducer = AudioNoiseReducer()

# Carregar seu arquivo
reducer.load_audio("seu_audio.wav")

# Aplicar filtro (ajuste a frequência de corte)
reducer.lowpass_filter(cutoff_freq=4000)  # Remove acima de 4kHz

# Salvar resultado
reducer.save_audio("audio_limpo.wav")

# Ver comparação
reducer.plot_comparison(cutoff_freq=4000)
```

## 🔧 Parâmetros Principais

- **cutoff_freq**: Frequência de corte em Hz (padrão: 4000)
  - 3000-4000 Hz: Remove chiados, preserva fala
  - 5000-6000 Hz: Remove ruídos, preserva música
  - 8000+ Hz: Remove apenas ruídos muito agudos

## 📊 O que o Projeto Faz

1. **Carrega áudio** usando librosa
2. **Aplica FFT** para ver todas as frequências
3. **Cria filtro passa-baixa** zerando frequências acima do corte
4. **Aplica IFFT** para voltar ao domínio do tempo
5. **Salva resultado** e mostra comparações visuais

## 🎵 Formatos Suportados

- WAV, MP3, FLAC, M4A (via librosa)
- Mono/Stereo (convertido automaticamente para mono)

## 🔍 Próximos Passos

- [ ] Filtro passa-alta (remove graves)
- [ ] Filtro notch (remove frequência específica como 60Hz)
- [ ] Filtro adaptativo (detecta ruído automaticamente)
- [ ] Interface gráfica simples
