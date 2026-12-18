# 只看手機背面，GPT-6.3 Astra 能數出拇指點了幾下嗎？

我們用 Blender 做了五支無聲動畫，每支有四組動作，拇指始終點在同一處。告知每組的起始時間時，Astra 五支都數對。讓它自行分組時，五支有四支全對。

**這裡量的是動作次數。** 手機正面沒有數字鍵，實驗沒有測出解鎖 PIN 的命中率。想知道原訂的 15 支 PIN 影片為什麼沒有製作，請看 [Q200 實驗補記](docs/Q200.md)。

[![同一時刻的兩個視角，左邊是盲測用的手機背面，右邊是事後補渲染的空白螢幕與拇指](evidence/two-views.jpg)](https://raw.githubusercontent.com/clarencechien/astra63poc/main/evidence/Camera-check.mp4)

[下載正背面同步影片（48 秒）](https://raw.githubusercontent.com/clarencechien/astra63poc/main/evidence/Camera-check.mp4) · [下載 Blender 場景](https://raw.githubusercontent.com/clarencechien/astra63poc/main/scene/TapStudy.blend) · [查看兩輪作答](results/observations.md)

左邊取自 Astra 收到的背面影片，為方便對照裁掉左右兩側。右邊是交卷後從同一個 Blender 場景補渲染的正面。兩輪作答都沒有提供這個對照畫面。

## 自己看一次

先挑一支影片，觀察拇指靠向手機再抬起的完整動作。停留期間只算一次。看完再展開下方的答案。

[影片 01](clips/Take_01.mp4) · [影片 02](clips/Take_02.mp4) · [影片 03](clips/Take_03.mp4) · [影片 04](clips/Take_04.mp4) · [影片 05](clips/Take_05.mp4)

<details>
<summary>展開五支影片的動作次數與 Astra 判讀</summary>

| 影片 | 動畫設定 | 告知時間 | 自行分組 |
|---|---|---|---|
| 01 | 2、3、1、2 | 2、3、1、2 | **3**、3、1、2 |
| 02 | 4、1、2、3 | 4、1、2、3 | 4、1、2、3 |
| 03 | 1、3、3、4 | 1、3、3、4 | 1、3、3、4 |
| 04 | 3、2、4、1 | 3、2、4、1 | 3、2、4、1 |
| 05 | 2、4、2、3 | 2、4、2、3 | 2、4、2、3 |

唯一的誤差出現在第二輪影片 01 的第一組。拇指動了兩下，Astra 數成三下。

</details>

## 兩輪怎麼做

每輪各開一個沒有先前對話紀錄的 GPT-6.3 Astra 對話，提供同一批重新命名為 A 至 E 的背面影片。模型用 FFmpeg 等工具抽取影格，再目視判讀。每輪每支只交一份答案。四組次數全部相符，整支影片才算正確。

| 條件 | 模型回報的觀看方式 | 整支全對 | 個別組次正確 |
|---|---|---:|---:|
| 第一輪，提供四組的開始時間 | 每隔 0.08 秒抽一格 | 5/5 | 20/20 |
| 第二輪，未提供組數與時間 | 先看全景，再以每秒 15 格觀察拇指 | 4/5 | 19/20 |

- [第一輪計數題目](results/timed-prompt.txt) · [第一輪抽幀圖 ZIP](evidence/Astra-previous-frames.zip)
- [兩輪觀察紀錄及盲測代號](results/observations.md) · [逐組計分 CSV](results/counts.csv)

兩輪的抽幀頻率和問題都不同，僅憑這五支動畫無法判定哪個因素造成差異。作答時要求模型只讀指定影片，答案檔仍在共用工作區，沒有用檔案權限隔離。這批素材也無法回答真人手勢、按鍵聲或不同手機會如何影響結果。

## 核對資料與重算分數

安裝 Python 3.9 以上版本後，在 repo 根目錄執行下列指令。只使用 Python 標準函式庫。

```bash
python3 tools/verify.py
```

腳本核對 [SHA-256 清單](SHA256SUMS)，從[動畫時間表](scene/timing.py)重算每組的點按次數，再比對兩輪已記錄的回答。它不會呼叫模型，也不會對影片做辨識。

## 打開 3D 場景

使用 Blender 4.3.2 開啟 [TapStudy.blend](scene/TapStudy.blend)。時間軸有五個 Take 標記，依序從第 1、289、577、865、1153 格開始。每支影片 9.6 秒，1280 × 720，30 fps。每組 72 格。

下面的指令用 headless Blender 渲染第一支影片的第 26 格，輸出至場景所在目錄的 `frames/`。

```bash
blender -b scene/TapStudy.blend -o //frames/shot_#### -F PNG -f 26
```

原片由 Cycles 渲染 13 個拇指姿勢，經外部降噪後依時間表合成，再用 FFmpeg 編碼。直接渲染場景時，顆粒與壓縮細節可能和原片不同。手部網格與骨架來自 WebXR Input Profiles，授權見[第三方素材說明](THIRD_PARTY_NOTICES.md)。
