#!/bin/sh
# 環境がリセットされたとき用：Docker Hub の公式イメージ voicevox/voicevox_engine から ENGINE を取り出して起動する
set -e
TAG=${1:-cpu-ubuntu24.04-0.26.2}
mkdir -p /home/claude/vvimg && cd /home/claude/vvimg
TOKEN=$(curl -s "https://auth.docker.io/token?service=registry.docker.io&scope=repository:voicevox/voicevox_engine:pull" | python3 -c "import sys,json;print(json.load(sys.stdin)['token'])")
A="Accept: application/vnd.oci.image.index.v1+json, application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json"
D=$(curl -s -H "Authorization: Bearer $TOKEN" -H "$A" https://registry-1.docker.io/v2/voicevox/voicevox_engine/manifests/$TAG | python3 -c "import sys,json;print([m['digest'] for m in json.load(sys.stdin)['manifests'] if m['platform']['architecture']=='amd64'][0])")
L=$(curl -s -H "Authorization: Bearer $TOKEN" -H "$A" https://registry-1.docker.io/v2/voicevox/voicevox_engine/manifests/$D | python3 -c "import sys,json;print(max(json.load(sys.stdin)['layers'],key=lambda l:l['size'])['digest'])")
curl -sL -o eng.tgz -H "Authorization: Bearer $TOKEN" https://registry-1.docker.io/v2/voicevox/voicevox_engine/blobs/$L
echo "$(echo $L | cut -d: -f2)  eng.tgz" | sha256sum -c -
tar xzf eng.tgz && rm eng.tgz
cd opt/voicevox_engine && nohup ./run --host 127.0.0.1 --port 50021 --cpu_num_threads 2 > /tmp/vv.log 2>&1 &
