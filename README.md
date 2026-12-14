# F1 2026 真實上海賽道 GLB 版 — iPhone 15 Pro 專屬適配

本專案已**完全移除程式生成賽道**，改為直接載入你的 `shanghai_international_circuit_2018_layout.glb`，並透過 Three.js 3D 射線貼地物理（Raycaster）沿真實賽道高低起伏行駛。

## 步驟 1：放入你的上海賽道 `.glb`（強烈建議先跑壓縮腳本）
因為原檔 `shanghai_international_circuit_2018_layout.glb` 達 **97.4 MB**，超出我的雲端環境單檔下載上限，且原檔貼圖直接載入 iPhone Safari 容易爆記憶體，請擇一操作：

### 推薦做法（防 iPhone Safari 閃退）
在電腦解壓本專案後，執行內附的一鍵壓縮腳本（需 Python + Pillow）：
```bash
pip install pillow
python3 optimize_track.py /你的路徑/shanghai_international_circuit_2018_layout.glb
```
腳本會將賽道內嵌貼圖壓至 1024px JPG/PNG，自動存到：
`assets/track/shanghai_international_circuit_2018_layout.glb`

### 免電腦做法（直接在 iPhone 選檔）
也可以直接把專案部署到 GitHub Pages 後，用 iPhone 15 Pro 開啟網頁，點車庫裡的 **「從手機選取賽道 GLB」**，直接挑選你 iPhone「檔案」裡下載好的賽道 `.glb`。

## 步驟 2：在 iPhone 15 Pro 上調整起跑點
因為我無法預先讀取 97.4 MB 賽道檔的精確起跑線座標，進入遊戲後：
1. 程式會自動偵測路面網格把車放上去。
2. 若初始落點不在大直道，點上方 **「換落點」** 快速切換，或直接開到起跑線後點 **「設為起點」**（會自動記在手機瀏覽器中，下次開啟直接從你設的起跑線出發）。


## 2026 F1 動力單元聲浪（5 大真實引擎供應商分車合成）

本專案已內建即時 6 層 Web Audio 2026 引擎合成器（對應 2026 新規：取消 MGU-H 後更直接的 V6 排氣聲浪與渦輪哨聲、350 kW MGU-K 電動馬達加速/煞車回充高頻嘯叫、升檔斷油聲與退檔回火），並在 `assets/audio/` 提供 7 支獨立 `.wav` 試聽檔：

- **Red Bull RB22**：Red Bull Ford DM01
- **Ferrari SF-26 / Cadillac MAC-26**：Ferrari 2026 PU（Cadillac 含客戶隊排氣共鳴微調）
- **Mercedes W17 / McLaren MCL40**：Mercedes-AMG 2026 PU（McLaren 含客戶隊進氣共鳴微調）
- **Aston Martin AMR26**：Honda RA626H（強化 Honda 招牌退檔粗糙回火聲）
- **Audi R26**：Audi 2026 PU（偏侵略性金屬感 V6 聲底與明顯 MGU-K 回充聲）
