# 人体の素体から作った怪異

- 素体：MakeHuman の base.obj・targets・rigs（CC0 1.0、https://github.com/makehumancommunity/makehuman の LICENSE.ASSETS）。`/tmp/mh/mh` に clone して使う
- `python3 spec.py hito kiki kage warai mane2 shitai jintai2 ichi2 onna` → `out/` に .hb（形・骨・重み）と .webp（色・法線＋粗さ）
- `g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC nz.cpp -o nz.so`、`pip install embreex trimesh`
- 確認：`python3 v.py 名前` → v_名前.png

## 驚かしの進行（fear.js）
気配（1〜3回）→ 館内の音が消える → 何も起きない／空振りの物音／驚かし → 休み。鬼が近いとき・追われているあいだは止まる。
参考にした考え方：Layers of Fear（緩めた直後に驚かす）、Alien: Isolation（圧を上げ下げする進行役、台本どおりの驚かしは一度しか効かない）、P.T.（同じ廊下が少しずつ変わる）、Amnesia（人の形を土台に崩す、死体のような色）、Still Wakes the Deep（予測できない動き）。
