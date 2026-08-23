"""Run script for prism.cpp model inference on Windows GPU+CPU offload.

Prerequisites:
- Model converted to .gguf format: NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf
- prism.cpp built and in PATH or ./prisma.cpp
- Windows 11 with NVIDIA GPU (any consumer card) + CPU
- Poco X7 Pro with 500GB for secondary storage/cache

Usage:
    python run.py                    # Show this help
    python run.py convert            # Show conversion instructions
    python run.py launch             # Run prisma.cpp with GPU/CPU offload
    python run.py test               # Check model status
    python run.py prisma             # Show prisma.cpp configuration
"""

import warnings
warnings.filterwarnings("ignore")

import os
import sys
import subprocess
import pathlib

BASE = pathlib.Path(__file__).parent.resolve()
MODEL_HF = "nvidia/NVIDIANemotron-3.5-Lightning-30B-A3B-NVFP4"
MODEL_GGUF = BASE / "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf"
PRISMA = BASE / "prisma.cpp" if (BASE / "prisma.cpp").exists() else pathlib.Path("prisma.cpp")


def main():
    if len(sys.argv) < 2:
        print("Uso:")
        print("  python run.py convert    - mostrar instrucoes de conversao HF para .gguf")
        print("  python run.py launch     - rodar prisma.cpp com offload GPU/CPU")
        print("  python run.py test       - verificar status do modelo .gguf")
        print("  python run.py prisma     - mostrar configuracao do prisma.cpp")
        return "HELP"

    action = sys.argv[1].lower()
    if action == "convert":
        print("=== Converter modelo HF para .gguf (instrucoes) ===")
        print("")
        print("OPCAO 1: optimum-quanto (mais simples, recomendado):")
        print("  python3 -c \"from optimum.quanto import quantize;")
        print("         quantize('nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4',")
        print("         './NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf', dtype='int4')\"")
        print("")
        print("OPCAO 2: llama.cpp convert.py:")
        print("  python3 convert.py --model_name_or_path nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4")
        print("  --out_type mlquant --out_name NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4")
        print("")
        print("NOTA: O resultado sera um arquivo .gguf ~20-25GB em Q4_K_M")
        print("   pronto para uso com prisma.cpp")
        print("")
        print("Observacao: Modelos MoE podem ter mismatches de shape;")
        print(" oquanto costuma resolver.")
        return "CONVERT_INFO"

    elif action == "launch":
        if not MODEL_GGUF.exists():
            print(" Modelo .gguf nao encontrado: " + str(MODEL_GGUF))
            print("Execute: python run.py convert (só gera instrucoes) ou coloque o .gguf na pasta")
            return "MODEL_MISSING"

        if not PRISMA.exists():
            print(" prism.cpp nao encontrado: " + str(PRISMA))
            print("Baixe/compile: git clone https://github.com/TogetherComputer/Prima-CPP.git")
            return "PRISMA_MISSING"

        print("=== Lancando prisma.cpp com offload GPU+CPU ===")
        print("")
        print("Modelo: " + str(MODEL_GGUF))
        print("Comando: ./prisma.cpp -m " + str(MODEL_GGUF) + " --gpu-layers 70 --cpu-layers -50 --main-gpu 0 --main-cpu 0 --threads 8")
        print("")
        print("Heuristica para RTX 5050: comecar com --gpu-layers 50")
        print("Se funcionar, aumente em 5 ate estabilizar.")
        print("Se der erro de memoria, diminua em 5.")
        print("")
        print("Pressione Ctrl+C para parar durante a execucao.")
        print("")

        try:
            cmd = [
                str(PRISMA),
                "-m", str(MODEL_GGUF),
                "--gpu-layers", "70",
                "--cpu-layers", "-50",
                "--main-gpu", "0",
                "--main-cpu", "0",
                "--threads", "8",
            ]
            subprocess.run(cmd, check=False)
        except KeyboardInterrupt:
            print("\n Interrompido pelo usuario.")

        return "LAUNCH_DONE"

    elif action == "test":
        print("=== Teste de status do modelo para prisma.cpp ===")
        print()

        if MODEL_GGUF.exists():
            size_gb = MODEL_GGUF.stat().st_size / (1024**3)
            print(" Modelo .gguf encontrado: " + str(MODEL_GGUF))
            print("   Tamanho: " + str(round(size_gb, 2)) + " GB")
            print()
            print("Status: Pronto para offload GPU+CPU no prisma.cpp")
            print()
            print("Comando de exemplo:")
            print("  ./prisma.cpp -m " + str(MODEL_GGUF) + " --gpu-layers 70 --cpu-layers -50 --main-gpu 0 --main-cpu 0 --threads 8")
            print()
            print("Para ajustar layers:")
            print("  - Se der erro de memoria VRAM, diminua --gpu-layers em 5")
            print("  - Se a CPU ficar muito sobrecarregada, diminua --cpu-layers (ex: -30)")
            sys.exit(0)
        else:
            print(" Modelo .gguf nao encontrado: " + str(MODEL_GGUF))
            print()
            print("Actions:")
            print("  1. Converter modelo HF para .gguf (veja: python run.py convert)")
            print("  2. Ou baixar um .gguf ja convertido de fonte confiavel")
            print()
            print("Sem o .gguf, o prisma.cpp nao roda.")
            sys.exit(1)

    elif action == "prisma":
        print("=== Configuracao do prisma.cpp ===")
        print("")
        print("Flags recomendadas para offload GPU+CPU:")
        print("  --gpu-layers 70    : Layers que cabem na VRAM da GPU")
        print("  --cpu-layers -50   : Layers offloaded para CPU (negativo = offload)")
        print("  --main-gpu 0       : GPU principal")
        print("  --main-cpu 0       : CPU principal")
        print("  --threads 8        : Threads da CPU para offload")
        print("")
        print("Ajustes para sua RTX 5050:")
        print("  - RTX 5050 geralmente tem 6GB ou 8GB de VRAM")
        print("  - Para 6GB: use --gpu-layers 50")
        print("  - Para 8GB: use --gpu-layers 60")
        print("  - Comece com 50 e ajuste +/- 5 ate funcionar estavel")
        print("")
        print("Monitoramento:")
        print("  - Use nvidia-smi durante a execucao para ver uso de GPU")
        print("  - Se CPU ficar 100%, diminua --gpu-layers")
        print("  - Se ficar lento, ajuste --threads da CPU")
        return "PRISMA_INFO"

    else:
        print(" Acao desconhecida: " + action)
        print("Use: python run.py convert | launch | test | prisma")
        return "UNKNOWN"


if __name__ == "__main__":
    main()