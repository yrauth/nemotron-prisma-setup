"""Test script for prism.cpp model .gguf status on Windows.

Checks if the .gguf model file exists and reports status.
Used before running prisma.cpp offload GPU+CPU.
Does NOT execute any commands - only reports status.
"""

import warnings
warnings.filterwarnings("ignore")

import sys
from pathlib import Path

BASE = Path(__file__).parent.resolve()
MODEL_GGUF = BASE / "NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf"


def main():
    print("=== Teste de status do modelo para prisma.cpp ===")
    print()

    if MODEL_GGUF.exists():
        size_gb = MODEL_GGUF.stat().st_size / (1024**3)
        print("[OK] Modelo .gguf encontrado: " + str(MODEL_GGUF))
        print("   Tamanho: " + str(round(size_gb, 2)) + " GB")
        print()
        print("Status: Pronto para offload GPU+CPU no prisma.cpp")
        print()
        print("Comando de exemplo (nao executado):")
        print("  ./prisma.cpp -m " + MODEL_GGUF + " --gpu-layers 70 --cpu-layers -50 --main-gpu 0 --main-cpu 0 --threads 8")
        print()
        print("Para ajustar layers:")
        print("  - Se der erro de memoria VRAM, diminua --gpu-layers em 5")
        print("  - Se a CPU ficar muito sobrecarregada, diminua --cpu-layers (ex: -30)")
        print()
        print("Result: READY")
        sys.exit(0)
    else:
        print("[X] Modelo .gguf nao encontrado: " + str(MODEL_GGUF))
        print()
        print("Actions (informacao apenas, nao executadas):")
        print("  1. Converter modelo HF para .gguf:")
        print("    python3 -c \"from optimum.quanto import quantize;")
        print("     quantize('nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4',")
        print("     './NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf', dtype='int4')\"")
        print()
        print("  2. Ou usar llama.cpp convert.py:")
        print("    python3 convert.py --model_name_or_path nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4")
        print("    --out_type mlquant --out_name NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4")
        print()
        print("WARNING: Sem o .gguf, o prisma.cpp nao roda.")
        print()
        print("Result: NEEDS_CONVERSION")
        sys.exit(1)


if __name__ == "__main__":
    main()