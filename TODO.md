# TODO.md - Nemotron 3.5 Lightning + prisma.cpp Setup
# Auditable session record - reciprocal commitments

## [ ] SESSION START
- [ ] Model identified: NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- [ ] Quantization target: Q4_K_M (~20-25GB) -> .gguf conversion
- [ ] Devices: Windows 11 PC (RTX 5050 GPU + CPU offload) + Poco X7 Pro (500GB storage/cache)
- [ ] Venv: C:\Users\lucas\Documents\nemotron-3.5-lightning\venv

## [ ] TASKS - USER COMMITMENTS
- [ ] 1. Convert model to .gguf format
  - Action: Use optimum.quantum ou llama.cpp convert.py para HF -> .gguf
  - Goal: Create NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.gguf compatível com prisma.cpp
  - Result: FAIL - MoE quantization_config custom não suportado por ferramentas disponíveis; llama.cpp DLL missing no Windows CPU-only

- [ ] 2. Test prisma.cpp GPU/CPU offload on Windows
  - Action: ./prisma.cpp -m modelo.gguf --gpu-layers 50 --cpu-layers -50 --main-gpu 0 --main-cpu 0 --threads 8
  - Goal: Model splits between GPU and CPU without Ollama, stable inference
  - Result: NOT_TESTED - Awaits successful .gguf conversion

- [ ] 3. Test with Poco X7 Pro as secondary storage
  - Action: Verify 500GB storage can host cache/offload files from PC inference
  - Goal: Distributed inference possible between PC + phone using 500GB
  - Result: NOT_STARTED

- [ ] 4. 1 question only (technical)
  - Action: User posts exactly 1 technical question
  - Goal: Direct answer without added technical friction

## [ ] TASKS - ASSISTANT COMMITMENTS
- [ ] Help convert model to .gguf format
- [ ] Help configure prisma.cpp flags for stable offload (RTX 5050: start with --gpu-layers 50)
- [ ] Record test results in this file
- [ ] No Ollama talk unless user asks step 2

## [ ] SESSION RULES (reciprocal)
- [ ] User: Exactly 1 question per session turn
- [ ] Assistant: 1 direct answer, no "pattern" lectures unless asked
- [ ] Either of us can mark [x] tasks as complete
- [ ] If test fails (FAIL): stop, investigate config

## [ ] STATUS (fill as we go)
- [ ] Model .gguf conversion: FAIL - MoE quantization_config custom incompatível com optimum.quanto e llama.cpp DLL missing no Windows CPU-only
- [ ] prisma.cpp GPU/CPU offload: NOT_TESTED - Awaits successful .gguf conversion
- [ ] Poco X7 Pro integration: NOT_STARTED
- [ ] Primary device chosen: NOT_CHOSEN

## [ ] LOG
- [ ] User action: _______________________________
- [ ] Assistant response: _________________________
- [ ] Task completion: ___________________________