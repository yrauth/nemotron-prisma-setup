@echo off
cd /d "%~dp0"
title Prism.cpp GPU/CPU Offload Launcher
echo.
=== Prism.cpp GPU/CPU Offload Launcher for Windows ===
echo.
echo Hardware: PC (NVIDIA GPU + CPU) + Poco X7 Pro (500GB)
echo Modelo: NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
echo Formato: .gguf (Q4_K_M equivalente ~20-25GB)
echo.
if exist prisma.cpp (
    echo [OK] prism.cpp encontrado na pasta atual.
) else (
    echo [AVISO] prism.cpp nao encontrado na pasta atual.
    echo Baixe em: https://github.com/TogetherComputer/Prima-CPP
    echo.
)
if exist NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf (
    echo [OK] Modelo .gguf localizado.
    echo Tamanho esperado: ~20-25GB (Q4_K_M)
) else (
    echo [AVISO] Modelo .gguf nao encontrado.
    echo Converta: python run.py convert
    echo.
)
echo.
echo Configuracao padrao de offload:
echo   GPU-layers: 70 (ajuste conforme sua VRAM)
echo   CPU-layers: -50 (offload para CPU)
echo   Threads: 8
echo.
echo Comandos disponiveis:
echo   python run.py convert  -> instrucoes de conversao HF para .gguf
echo   python run.py launch   -> rodar offload GPU+CPU com prisma.cpp
echo   python run.py test     -> verificar status do modelo
echo.
echo.
echo Prisma.cpp pronto para execucao.
echo Exemplo de comando:
echo   ./prisma.cpp -m NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf --gpu-layers 70 --cpu-layers -50 --main-gpu 0 --main-cpu 0 --threads 8
echo.
echo Pressione qualquer tecla para continuar ou Ctrl+C para sair...
timeout /t 3 >nul
echo.
echo Verificando prerequisitos...
echo.

:: Verifica modelo .gguf
if exist NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf (
    echo OK: Modelo .gguf localizado.
) else (
    echo AVISO: Modelo .gguf nao localizado.
    echo Execute python run.py convert para ver instrucoes.
)

echo.
echo Prisma.cpp configuracao pronta.
echo Para iniciar offload, execute: python run.py launch
echo.