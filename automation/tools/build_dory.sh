#!/usr/bin/env bash
# Build the NVIDIA Dory2 llama.cpp fork (looped architecture, PR #32766 not yet in a release) into
# ~/llm/src/dory-llama.cpp, then release the Dory queue entries from hold. A failure leaves them on
# hold, so a broken build costs nothing but the build.
set -u
export PATH=/usr/local/cuda/bin:$PATH CUDACXX=/usr/local/cuda/bin/nvcc
SRC=~/llm/src; LOG=~/llm/logs/lab-runner.log; BUILD=~/llm/logs/dory-build.log
PIN=c7a2009584dce855eb7dece379010e89f1ceb521   # the card pins this commit; a moving branch is not a record
cd "$SRC" && rm -rf dory-llama.cpp
{ git clone -q --branch nemotron-academia https://github.com/shan18/llama.cpp.git dory-llama.cpp \
  && cd dory-llama.cpp && git checkout -q "$PIN"; } >"$BUILD" 2>&1 \
  || { echo BUILD_FAIL >>"$BUILD"; echo "[dory] clone/checkout failed (see $BUILD)" >>"$LOG"; exit 1; }
{ cd "$SRC/dory-llama.cpp" && git log --oneline -1 \
  && cmake -B build -DGGML_CUDA=ON -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release -DLLAMA_CURL=OFF \
       -DCMAKE_CUDA_ARCHITECTURES=121 -DLLAMA_BUILD_UI=OFF -DLLAMA_USE_PREBUILT_UI=OFF \
       -DCMAKE_BUILD_RPATH='$ORIGIN' -DCMAKE_SKIP_INSTALL_RPATH=ON \
  && nice -n 19 cmake --build build -j 8 --target llama-server llama-cli \
  && ./build/bin/llama-server --version 2>&1 | head -3 && echo BUILD_OK; } >>"$BUILD" 2>&1
grep -q BUILD_OK "$BUILD" || { echo "[dory] build failed; entries stay on hold (see $BUILD)" >>"$LOG"; exit 1; }
python3 - <<'PY'
import json, os
p = os.path.expanduser("~/llm/queue.json"); q = json.load(open(p))
for e in q["entries"]:
    if e["engine"] == "dory":
        e.pop("hold", None)
t = p + ".tmp"; json.dump(q, open(t, "w"), indent=1, ensure_ascii=False); os.replace(t, p)
PY
echo "[dory] build ok; Dory entries released from hold" >>"$LOG"
