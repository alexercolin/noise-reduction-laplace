"""
Script de instalação e execução automática
Instala dependências e roda o exemplo
"""

import subprocess
import sys
import os


def install_requirements():
    """Instala as dependências necessárias"""
    print("📦 Instalando dependências...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependências instaladas com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao instalar dependências: {e}")
        return False


def run_example():
    """Executa o exemplo"""
    print("\n🎵 Executando exemplo...")
    try:
        subprocess.check_call([sys.executable, "example.py"])
        print("✅ Exemplo executado com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao executar exemplo: {e}")
        return False


def main():
    """Função principal"""
    print("🚀 Configuração Automática do Projeto de Redução de Ruído")
    print("=" * 60)
    
    # Verificar se estamos no diretório correto
    if not os.path.exists("requirements.txt"):
        print("❌ Erro: Execute este script na pasta do projeto!")
        return
    
    # Instalar dependências
    if not install_requirements():
        return
    
    # Executar exemplo
    if not run_example():
        return
    
    print("\n🎉 Projeto configurado e testado com sucesso!")
    print("\n📁 Arquivos gerados:")
    print("   - teste_com_ruido.wav")
    print("   - teste_limpo_original.wav") 
    print("   - teste_filtrado.wav")
    print("\n📖 Próximos passos:")
    print("   1. Ouça os arquivos gerados para comparar")
    print("   2. Teste com seus próprios arquivos de áudio")
    print("   3. Ajuste a frequência de corte conforme necessário")


if __name__ == "__main__":
    main()
