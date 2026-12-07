#!/bin/bash
# Monta o kit de produção do @iacomprosa em /home/claude/k (fontes, marca, produtores).
set -e
K=/home/claude/k; D=$(cd "$(dirname "$0")" && pwd)
mkdir -p $K/fonts $K/marca $K/produtor
cp "$D"/produtor/*.py $K/produtor/; cp "$D"/marca/*.svg $K/marca/
cd $K/fonts
for p in nunito nunito-sans; do
  [ -d fontsource-$p-5.3.0 ] && continue
  t=$(npm pack @fontsource/$p@5.2.5 -q 2>/dev/null | tail -1); mkdir -p fontsource-$p-5.3.0; tar xzf "$t" -C fontsource-$p-5.3.0
done
pip install -q playwright scipy numpy pillow 2>/dev/null || true
CH=$(which google-chrome chromium chromium-browser 2>/dev/null | head -1)
sed -i "s#p.chromium.launch([^)]*)#p.chromium.launch(executable_path=\"$CH\")#" $K/produtor/*.py
echo "kit pronto em $K (navegador: $CH)"
