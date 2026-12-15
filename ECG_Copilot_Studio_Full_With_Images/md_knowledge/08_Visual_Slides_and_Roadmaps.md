# ECG Visual Slides, Product Roadmaps, Migration Plans & Charts

> 本檔案整理自 Excel 各工作表內嵌之 **107 張簡報截圖、Product Roadmap、EOL Migration Plan、組織架構圖與市場價格趨勢圖**。
> 每張圖片均保留原始圖檔路徑（`https://eiot.blob.core.windows.net/product/images/slides_and_charts/...`），上傳至 SharePoint / 圖床並執行 `sync_images_and_vlm.py --base-url <URL>` 即可轉為可點擊連結。

---

## 1. 組織架構與策略重點 (ACL)

### 2026 ECG Organization & Key Strategy (`ACL_slide_01_r37c1.png`)
- **Image**: [View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ACL/ACL_slide_01_r37c1.png)
- **Emb. Computing Group (BG)**: Aaron Su
  - **Marketing**: Crystal Hsu, VickyCJ Chou | **SCM**: Aling Juang | **HRBP**: Max Yen | **BP&A**: Chloe11 Chen
  - **New Technology Development**: James Wang
- **SBU / PD Heads**:
  - **AIMB**: Irene Wu | **ESBC**: James Wang | **SOM**: Andrea Lin
  - **Arm Computing (BU)**: Aaron Su → **RISC-HQ**: Andrea Lin | **SOM / Arm Special Force Team**: Johnny Liang
  - **Emb. DTOS**: Raymond Hsing → **DTOS-HQ**
  - **AS&R**: Cadie Chou → **Robot & Drone**, **BDM**: Stephen Liu, **Medical** (New Plan)
  - **WISE-Edge+**: Joe Chen
  - **Embedded CN**: SIMB (長春 + 1), RISC-CN (Hanfei Zhang), DTOS-CN
- **Shared Functions**: WEDA Implementation (Aaron Su), Emb Design in Platform AE (Chesung Liu), AS&R AE (Jackch Lin), AIM-Linux TSU (Charles Huang), BIOS & DQA (Jackie Wang), Software RD (Louis Lu), Hardware RD (Able Yang, Alex Huang, Jacques Wu), Layout/SI/PW (Kaiyuan Cheng), ME/SE/Thermal (Eric Liu), SCM (Aling Juang), IPDM (Emily Hsieh).
- **2026 Strategic Initiatives**:
  1. Enlarge investment on **Arm Business**
  2. Extend AS&R business to **Medical**
  3. Enable **Emb CN BU** for China market
  4. Adopt **WEDA** as a Core ECG Competency
  5. Enhance **Multi-Technology Platform** management
- **Org Update**: System PDs are integrated into **ISG2** from Aug. 1st, 2026.

### 2026 Embedded Marketing Organization (`ACL_slide_02_r64c1.png`, Effective 1st Oct.)
- **Image**: [View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ACL/ACL_slide_02_r64c1.png)
- **Embedded Marketing Head**: Steve Chang
- **Marketing Team 1 (Edge Computing & ACG — Franny Yeh x 5)**:
  - **ACG** (Christina Chao): MEB/IEM/Mission Critical/ESS; Gaming Sector (Franny Yeh)
  - **ECG** (Cindy Liu): Arm Computing Qualcomm/ARM (Jean Chang), Arm Computing MTK/NXP & AIMB (Grace Lin), X86 New Platform & AMD SOM/ESBC (Emily Hsieh), AS&R & BESS/EV Infra (Cindy Liu)
- **Marketing Team 2 (Edge AI/SW, ISG2 & IPMG — Crystal Hsu x 6)**:
  - **ISG2** (Lina Liu): Edge Systems & Intel ARK/EPC (Lina Liu), Edge AI Systems AIR/DS (Kimmy Yip)
  - **IPMG** (Pamela Huang): IDS/ITD/SQ (Pamela Huang), Edge Connectivity AIW/EAI/CAM (TBH)
  - **Edge AI & SW** (Rachel Hung): Edge AI Solutions & NVIDIA (Rachel Hung), Edge SW & Security / SW Services & Distribution (Shelly Tung)
- **On-line Marketing (Embedded Sector — Franny Yeh x 2)**: HsiaoYu Li

---

## 2. 關鍵料件漲價與交期流程圖表 (NEWs & LT)

### E Glass Price Trend (`NEWs_slide_01_r6c7.png`)
- **Image**: [View Chart](https://eiot.blob.core.windows.net/product/images/slides_and_charts/NEWs/NEWs_slide_01_r6c7.png)
- **內容重點**：E-Glass（PCB 玻纖布關鍵材料）價格指數自 2024 年 1 月（基準 100%）一路飆升至 2026 年 3 月：
  - `1080 E`: 100% → **239%**
  - `1067 E`: 100% → **215%**
  - `1027 E`: 100% → **209%**
  - `2116 E`: 100% → **203%**
  - `1037 E`: 100% → **192%**
  - `1035 E`: 100% → **175%**
  - `7628 E`: 100% → **160%**

### LME Copper Official Prices Graph (`NEWs_slide_02_r19c7.png`)
- **Image**: [View Chart](https://eiot.blob.core.windows.net/product/images/slides_and_charts/NEWs/NEWs_slide_02_r19c7.png)
- **內容重點**：LME 銅價自 2024/12/31 約 **$7,334.5/tonne** 持續攀升至 2026/09 接近 **$15,034.5/tonne**（翻倍成長），直接推升 PCB 與銅箔基板（CCL）成本。

### New PO / Backlog Lead Time & Grey Market PPV 流程圖 (`LT_slide_01_r27c1.png`)
- **Image**: [View Diagram](https://eiot.blob.core.windows.net/product/images/slides_and_charts/LT/LT_slide_01_r27c1.png)
- **New PO / New Project**（PM 須提供 ITP 並加註 RAM/SSD 成本備註）：
  1. 原廠供應商採購 RAM IC & eMMC/SSD：預估 PCBA ETD Lead Time **24+ Weeks**。
  2. 透過現貨市場（Grey market）採購關鍵料件：預估 Lead Time **8~9 Weeks**（客戶須於 1~2 天內確認是否採現貨，或由客戶指定較便宜貨源並依實調整報價）。
- **Backlog 訂單**：若客戶要求提前拉貨（pull in），或我方無法吸收現貨漲幅，由 PM 啟動 **NRE-PPV**（open market）流程與客戶協商分攤。

---

## 3. 新平台趨勢與 WEDA 架構 (PLT)

- **Heterogeneous Computing Platform Trend (`PLT_slide_03_r69c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_03_r69c1.png)
  - 依 AI Perf vs. CPU Perf 與功耗（15W / 30W / 100W）定位各晶片：i.MX 93 (0.5 TOPS) → i.MX 95 (2 TOPS) → Dragonwing Q6 (12 TOPS) → AMD Ryzen 8000 (16 TOPS) → Dragonwing IQ8275 / Intel Core Series 3 (40 TOPS) → AMD Ryzen AI P100 (80 TOPS) → Intel Core Ultra 300 (90 TOPS) → Dragonwing IQ9075 (100 TOPS) → AMD X100 (126 TOPS) → Jetson Orin (138 TOPS) → Intel Core Ultra X 300 (180 TOPS) → Jetson Thor (300~517 FP8)。
- **Intel-Based Product Developing Plan (`PLT_slide_04_r105c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_04_r105c1.png)
  - **HPC**: ICL (`SOM-5993`, `SOM-D580`) → Grand Ridge (`SOM-5994`) → Granite Rapid-D
  - **Desktop/LGA (Nova Lake-S)**: `AIMB-2711`, `AIMB-2811` (Q3'26), `AIMB-5811` (Q3'26), `MIO-4372`
  - **Mobile/BGA (Panther Lake-H)**: `AIMB-234`, `MIO-5381`, `SOM-5886`, `SOM-M250`, `SOM-6886`, `ARK-2252`, `AIR-355`, `DS-281`
  - **Mobile/BGA (Wildcat Lake)**: `AIMB-2110`, `MIO-5356`, `MIO-2376`, `SOM-2534`, `SOM-6534`, `SOM-7534`, `ARK-1252`
  - **Low Power (ADL-N/ASL/Twin Lake)**: `AIMB-219`, `MIO-5854`, `MIO-5154`, `MIO-5354`, `MIO-2364`, `SOM-6833`, `SOM-2533`, `ARK-1222`
- **AMD-Based Product Developing Plan (`PLT_slide_05_r137c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_05_r137c1.png)
  - **Desktop/LGA Ryzen 9000**: `AIMB-523`, `AIR-420` | **EPYC 8004 → 9006-S8 (Venice SP8)**: `AIMB-593`, `SOM-E781`, `AIR-540`, `SOM-E782` (Q3 Early Design) | **EPYC 4005**: `AIMB-523E`, `AIR-420`
  - **Mobile AI WS (X100)**: `MIO-4371`, `ACK-4371` (Q2 Early Design) | **P100**: `AIMB-2211`, `MIO-5380`, `SOM-6874`, `ACK-5380`
  - **R8000**: `AIMB-2210`, `SOM-6873`, `ARK-3535`, `EPC-B2210N`, `EPC-T4210`, `AIR-410` | **R2000**: `AIMB-228R`, `SOM-5871`, `DS-351`, `DS-084`, `DS-354`, `DS-054`
- **WEDA (WISE-Edge Developer Architecture) & WEDA-Ready Linux (`PLT_slide_06` & `PLT_slide_07`)**：
  - [WEDA Architecture](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_06_r175c1.png) | [WEDA-Ready Linux](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_07_r213c1.png)
  - **WEDA-Ready Linux 支援型號**：
    - AMD Ryzen: `MIO-5380`, `AIMB-2211`, `SOM-6874`
    - Qualcomm IQ9: `AIR-055`, `AFE-A503`, `ASR-A503`, `AOM-6741`
    - NVIDIA Jetson AGX Thor: `AIR-075`, `AFE-A702`, `ASR-A702`, `AIMB-294`
    - Intel Core Ultra Series 3: `AIR-355`, `ARK-2252`, `DS-281`, `DS-087`, `SOM-M250`, `MIO-5381`, `AIMB-234`, `SOM-5886`, `SOM-6886`
- **ECG Platform Development Trend & Embodied Intelligence (`PLT_slide_08` ~ `PLT_slide_09`)**：
  - [ECG Trend](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_08_r238c1.png) | [Physical AI to Embodied Intelligence](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_09_r266c1.png)
  - 四層架構：Cognitive Brain (IGX Thor T5000/T7000 + RTX Pro 6000, AMD X100+FPGA, Intel Razor Lake-AX) → Cerebellum/VLA (AGX Thor, Dragonwing IQ10, Intel PTL/NVL, AMD P100) → Spine/CV (Wildcat Lake, Dragonwing Q6/IQ8) → Hard Real-time Control (NXP i.MX952/937, Dragonwing IQ2)。

---

## 4. ESBC Product Roadmap & Star Products (ESBC)

- **ESBC New Product Overview Q2'26 (`ESBC_slide_01_r15c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_01_r15c1.png)
  - `ASR-D501` (QCS6490, 12 TOPS, 100x60mm), `ASR-A503` (IQ-9075M, 100 TOPS, 4" SBC), `MIO-5356` (Wildcat Lake, 3.5" SBC), `MIO-5380` (AMD P100, 50 TOPS NPU), `MIO-5381` (Panther Lake, USB4, MIPI-CSI), `MIO-2376` (Wildcat Lake, 2.5" SBC, LPDDR5+UFS), `MIO-4371` (AMD X100, 16 Zen5 for Physical AI, Q3'27), `MIO-5880` (Intel Nova Lake-H, +200 TOPS, Q3'27)。
- **Star Product Highlights (`ESBC_slide_02` ~ `ESBC_slide_06`)**：
  - `MIO-5355` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_02_r41c1.png)): QCS6490/5430, MIT/MIC 皆已 MP, 支援 Yocto/WoA/Ubuntu, 提供 Lite SKU（0~60°C, 64GB eMMC）。
  - `MIO-5356` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_03_r70c1.png)): Wildcat Lake, NPU 18 TOPS, USB4 + PD 100W, External RTC, 預留 Ignition 車載設計, EdgeBMC。
  - `MIO-5380` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_04_r101c1.png)): AMD P100, Zen 5 最高 12 Cores, NPU 50 TOPS, MCIO (PCIe Gen4 x4), -40~85°C, EdgeBMC。
  - `MIO-5381` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_05_r132c1.png)): Intel Panther Lake-H, 最高 16 Cores, GPU 40~120 TOPS + NPU 50 TOPS, USB4+PD 100W+MIPI-CSI, -40~85°C。
  - `MIO-2376` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_06_r163c1.png)): 2.5" SBC, Wildcat Lake, On-board LPDDR5 & UFS, NPU 18 TOPS, USB4+PD 100W, -40~85°C。
- **ESBC Roadmaps (`ESBC_slide_07` ~ `ESBC_slide_09`)**：
  - [Industrial Grade Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_07_r195c1.png) | [Commercial Grade Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_08_r230c1.png) | [Lifecycle List](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_09_r265c1.png)

---

## 5. AIMB Product Overview, Roadmaps & Star Products (AIMB)

- **AIMB Product Overview Q2 2026 (`AIMB_slide_02_r17c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_02_r17c1.png)
  - **Star Products（星號主推）**：`AIMB-292` (MXM GPU), `AIMB-279 B1`, `AIMB-289 A2`, `AIMB-2210` (AMD R8000), `AIMB-219 B1` (DDR5), `AIMB-523` (AMD Ryzen 9000), `AIMB-588 B1` (Bartlett Lake 65W)。
  - **EOL 區**：`AIMB-232`, `AIMB-215`。
- **Target Applications Portfolio (`AIMB_slide_03_r26c4.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_03_r26c4.png)
  - GPU Edge AI: `AIMB-288E`, `AIMB-292`, `AIMB-592` | Medical: `AIMB-279`, `AIMB-289`, `AIMB-588` | Machine Vision: `AIMB-208`, `AIMB-508`, `AIMB-523` (6x 2.5GbE) | Self-Service KIOSK: `AIMB-219`, `AIMB-2210`, `AIMB-233`。
- **MXM GPU Mini-ITX (`AIMB_slide_08_r197c4.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_08_r197c4.png)
  - `AIMB-288E` (MXM Type-A, max 60W, up to 17.7 TFLOPS: T1000/A500/A2000/RTX 2000A/2000B) vs. `AIMB-292` (MXM Type-B/B+, max 115W, up to 42.6 TFLOPS: RTX A4500/3500A/5000A)。
- **Intel Atom & Entry Level Alternative (`AIMB_slide_09_r214c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_09_r214c1.png)
  - `AIMB-215` (Bay Trail, 2026 EOL PCN-A260601) / `AIMB-217 A3` (Apollo Lake, 10Y) → 建議升級至 `AIMB-218 A2` (EHL, 2031), `AIMB-219 A1/B1` (ADL-N/ASL/Twin Lake, 2033~2035), `AIMB-228R A2` (AMD R2000, 2032), `AIMB-2110` (Wildcat Lake + Moon Lake, 2027/Q3 MP, 2036)。
- **Star Product Slides**：
  - `AIMB-2711` Nova Lake-S ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_10_r246c1.png)): PCIe Gen5 x16, USB4 40Gbps, 2x 2.5GbE, MP May 2027。
  - `AIMB-2211` AMD P100 ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_11_r282c1.png)): 50 TOPS NPU, 128GB DDR5, 7x USB3.2, PCIe x8 dGFX, MP Feb 2027。
  - `AIMB-234` Panther Lake-H ([Slide 1](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_12_r317c1.png), [SKU Plan](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_13_r351c1.png)): Peak 180 TOPS, 128GB DDR5-7200, 分 Performance SKU (25W) 與 Rugged SKU (15W, -40~85°C, 2mm 厚 PCB)。
  - `AIMB-593` AMD EPYC 8004 ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_14_r381c1.png)): Up to 64 cores, 576GB DDR5, up to 5x PCIe Gen5 x16。
  - `AIMB-219 B1` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_01_r6c40.png)): 支援 DDR5，A1(DDR4) 與 B1(DDR5) I/O 腳位一致便於移轉。

---

## 6. SOM Roadmap & EOL Migration Plans (SOM)

- **SOM Overall Roadmap (`SOM_slide_01_r23c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_01_r23c1.png)
- **三大關鍵 Migration Plans（Sales 必備替代方案比較表）**：
  1. **COMe Type 7: `SOM-5992` (EOL) / `SOM-5993` (CPU Shortage) → `SOM-5994` (Intel Grand Ridge)** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_02_r69c1.png))
     - 優勢：2x CPU 效能、DDR5-5600 128GB、PCIe Gen4 + 4x 10G KR。8-core CPU Mark：`SOM-5992` (11,133) → `SOM-5994` P6942-3 16C (16,955)，且 CPU 成本大幅降低。
  2. **COMe Basic Type 6: `SOM-5897` (EOL) / `SOM-5883` (PCH Shortage) → `SOM-5885` (Better Value) / `SOM-5886` (Powerful GPU & AI, 180 TOPS) / `SOM-5887` (Nova Lake-H, 200+ TOPS)** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_04_r160c1.png))
     - CPU Mark 跳升：6,985 (`SOM-5897`) → 26,255 (`SOM-5885`) → 27,812 (`SOM-5886`) → 33,374 Est. (`SOM-5887`)。
  3. **COMe Compact Type 6: `SOM-6897` (EOL) / `SOM-6884` (CPU Shortage) → `SOM-6886 A1` (Intel Panther Lake, 180 TOPS) / `SOM-6874` (AMD P100, 80 TOPS, 高能效)** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_05_r204c1.png))
     - CPU Mark 跳升：4,472 (`SOM-6897`) → 12,739 (`SOM-6884`) → 27,943 Est. (`SOM-6886 A1`) / 25,039 Est. (`SOM-6874`)。
  4. **Entry Models Migration (`SOM_slide_14_r565c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_14_r565c1.png)
     - Bay Trail (EOL)、APL/EHL/ADL/ASL (Intel Supply Issue) → 建議自 2027 Q3 起轉移至 **Wildcat Lake (`SOM-2534`, `SOM-7534`, `SOM-6834`) & Moon Lake**（支援至 Q1'36）。
- **Star Product Highlights**：
  - `SOM-5886` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_06_r249c1.png)): Panther Lake-H 180 TOPS, 現已 MP。
  - `SOM-6874` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_07_r293c1.png)): AMD P100, CPU Mark 37,559, 3D Graphic Mark 8,516。
  - `SOM-5887` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_08_r339c1.png)): Nova Lake-H, 200+ TOPS, DDR5-8000, MP Jul 2027。
  - `SOM-M250` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_10_r384c1.png)): COM-HPC Mini, Panther Lake-H, 20+ design-in (Biz Scope $20M), 內附 Appropho GMSL Camera 相容清單 (IMX415, IMX335, AR0234, AR0822)。
  - `SOM-6886 A1/B1` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_11_r429c1.png)): A1 支援 DDR5 128GB、B1 支援 LPDDR5 64GB，搭配 `SOM-CM10` 支援最高 8x GMSL。
  - `SOM-2534` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_13_r520c1.png)): SMARC 2.2 Wildcat Lake-U, 40 TOPS, Onboard UFS 512GB (+3x vs eMMC)。

---

## 7. Systems (ARK / EPC / DS) Roadmaps & Star Products (EBC,DS)

- **三大系統 Roadmap**：
  - **DS Series Product Roadmap** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_01_r24c17.jpg)): Compact (`DS-410/450/430`), DooH (`DS-330/540/380/354/381/351/382/352`), SDM-L (`DS-202/230/281/231/282`), Ultra Slim (`DS-082/084/054/052/055/085/086/087/088/011/015/013`)。
  - **ARK Series Product Roadmap** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_02_r25c1.png)): Performance (`ARK-3533/3534/3535/3537`), Flexible (`ARK-2232L/2251/2252/2233/2253`), DIN Mount (`ARK-1250/1251/1252/1221/1222`), Ultra Compact (`ARK-1125H/1125C/1126H`)。
  - **EPC Product Roadmap** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_17_r241c1.png)): B3000 (`EPC-B3000/B3522/B3588/B3508`), B2000 (`EPC-B2000H/B2710H/B2000N/B2278/B2208/B2210N`), T4000 Slim (`EPC-T5294/T428A/T4218/T4219/T4219B/T4210/T4234`), M5000 (`EPC-M5377/M5381`)。
- **關鍵亮點投影片**：
  - **ARK IEC 62443 Pre-Certified Solutions (CRA Ready)** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_13_r187c1.png)): `ARK-3534` 已獲 BV 認證，`ARK-1222` (Dec 2025)、`ARK-1251` (Feb 2026)、`ARK-3535` (Aug 2026) 陸續完成；搭配 ONEKEY 進行 SBOM & CVE 監控，對應 EU CRA 2026/09/11 通報義務與 2027/12/11 強制合規。
  - **ARK-3534 & ARK-3533 (Bartlett Lake-S)** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_09_r135c1.png)): 支援 Core 7 251E (24C), Core 9 273PE (12P-Core), Core 5 223PE (8P-Core)，DDR5 96GB，附 ABB 機械手臂 AI 視覺檢測案例。
  - **ARK-2252** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_07_r107c1.png)): Intel 18A Panther Lake 180 TOPS, TCC & TSN, PoE, M.2 iDoor。
  - **ARK-3535** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_11_r161c1.png)): AMD Ryzen 8000, 38 TOPS, EdgeBMC, IEC 62443-4-2。
  - **DS-011 / DS-015 / DS-054 / DS-085 / DS-281 / DS-380 / DS-540**：各型號 1-page 產品亮點均已完整收錄於 `slides_and_charts/EBC_DS/`。

---

## 8. ARM / RISC Roadmaps, Carrier Matrix & Star Products (Arm)

- **完整 Roadmap 系列**：
  - [Advantech SoC Adoption Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_01_r14c15.jpg) | [AI on Module Overview](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_02_r14c28.jpg) | [RISC Platform Adoption & Form-Factor Plan](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_03_r15c1.jpg)
  - [RISC Modular Roadmap (excl. RK)](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_04_r46c1.jpg) | [RISC-CN Products Roadmap (RK/Allwinner)](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_05_r47c28.jpg) | [RISC SBC, MB, Box Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_06_r49c15.jpg)
  - [OSM Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_07_r79c1.jpg) | [SMARC Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_10_r110c1.jpg) | [Edge System Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_16_r206c1.jpg)
- **Carrier Board Matrix（載板相容對照表 — 重要）**：
  - **SMARC & OSM** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_13_r141c15.jpg)):
    - `AOM-DB6500` (SMARC 2.2 Proprietary) ↔ `AOM-6741` (IQ-9)
    - `AOM-DB6700` (SMARC 2.2) ↔ `AOM-5721` (QCS6490), `AOM-6731` (IQ-X)
    - `SOM-DB2510` (SMARC 2.0/2.1.1) ↔ `ROM-5722` (i.MX8M Plus), `AOM-5521` (i.MX95)
    - `ROM-DB5901` (SMARC 2.0) ↔ `ROM-5620`, `ROM-5720`, `ROM-5721`
    - `AOM-DK2521` ↔ `AOM-2521` | `AOM-DK2721` ↔ `AOM-2721` | `ROM-DK2820` ↔ `ROM-2820` | `ROM-DK2620` ↔ `ROM-2620`
  - **Qseven / RTX / COMe** ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_14_r170c15.jpg)):
    - `ROM-7720WO` ↔ `ROM-7720` | `ROM-DB7502` ↔ `ROM-7510` | `ROM-DB7501` ↔ `ROM-7421` | `ROM-DB3900` ↔ `ROM-3620` / `ROM-3420` | `SOM-DB5920` ↔ `ROM-8720`
- **軟體生態**：`BSP Launcher` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_17_r206c14.jpg)) 支援 NVIDIA Jetson、NXP i.MX8/9、Qualcomm QCS6490、Rockchip RK3568 統一燒錄與建置；`AIM-Linux Community` (`forum.aim-linux.advantech.com`) ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_18_r171c1.jpg))。

---

## 9. AS&R Robotics & Drone Roadmaps (ASR)

- **Robot Board Product Roadmap (`ASR_slide_01_r15c1.jpg`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_01_r15c1.jpg)
  - Robotic Suite 1.1 → 2.0 (Q1'26) | Humanoid: `ASR-A702` (Thor 2070 TFLOPS), `ASR-A901` (Core Ultra + Jetson, Q1'26), `ASR-A703` (IQ10 350/700 TOPS, Q2'26) | Cobot: `ASR-A701`, `ASR-A503` (IQ9075M, Jul'26), `ASR-A504` (Panther Lake 180 TOPS) | AMR: `ASR-A501`, `ASR-A502`。
- **Robot System Product Roadmap (`ASR_slide_02_r15c14.jpg`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_02_r15c14.jpg)
  - Cobot/Special Vehicle: `AFE-R750` (Orin 275 TOPS), `AFE-A702` (Thor 2070 TFLOPS, Apr'26), `AFE-A503` (IQ9075M, Jul'26), `AFE-A504` (Panther Lake 180 TOPS) | AMR/Forklift: `AFE-R770`, `AFE-R760`, `AFE-R761`。
- **Drone Module Product Roadmap & Strategy (`ASR_slide_03` ~ `ASR_slide_07`)**：
  - [Drone Roadmap](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_03_r56c1.jpg): `AOM-2721` (OSM), `ASR-D501` (QCS6490, 12 TOPS, Aug'26), `AOM-6741` (IQ9, 100 TOPS, Q3'26), `ASR-D701` (IQ9, 100 TOPS, Auto-Pilot, Q2'26)。
  - [ASR-D501 Highlight](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_07_r143c1.jpg): 專為無人機設計，5x MIPI-CSI, 2x CAN FD, 5~12V 電池供電, -20~60°C Fanless。
  - [Environment Complexity Classification](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_08_r144c19.jpg): Indoor (2D LiDAR + 9-axis IMU) → Complex Vision (3D Camera GMSL) → Outdoor & High AI Vision (3D LiDAR + Stereo GMSL Camera)。

---

## 10. Edge AI (AIR Series) Roadmap & Star Products (EI)

- **AIR Series Product Roadmap (`EI_slide_01_r19c1.png`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_01_r19c1.png)
  - **Edge AI HPC**: `AIR-510 (4U)`, `AIR-520 (4U)`, `AIR-540 (4U)` (EPYC 8004, 6x PCIe x16, Nov'26), `AIR-541` (EPYC 9005), `AIR-410`, `AIR-420`, `AIR-411` (Bartlett Lake-S, Oct'26), `AIR-427A` (IGX T7000 2070 TFLOPS, POC), `AIR-421` (Nova Lake-E/S, Q4'26)。
  - **AI Appliance**: `AIR-310`, `AIR-355` (Panther Lake 180 TOPS + MXM, Dec'26), `AIR-120`, `AIR-150`, `AIR-151` (Wildcat Lake 40 TOPS, Mar'27), `AIR-356` (AMD X100, Q4'26)。
  - **AI Gateway**: `AIR-020R`, `AIR-021`, `AIR-075A` (Thor T5000 2070 TFLOPS), `AIR-075B` (Thor T4000 1200 TFLOPS, Oct'26), `AIR-022` (Orin Nano 2, 78 TOPS, Q4'26), `AIR-073` (Thor T3000/T2000, 200 TOPS, Q4'26), `AIR-030`, `AIR-055` (IQ9075 100 TOPS, 36GB), `AIR-050` (IQ-X 45 TOPS, Nov'26), `AIR-056` (IQ10 350 TOPS, Q3'26)。
- **Star Product 1-Page Highlights (`EI_slide_04` ~ `EI_slide_12`)**：
  - `AIR-540` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_12_r189c1.jpg)): Born for LLM Post-Training, EPYC 8004 (64C), 576GB DDR5, 4x GPU, 整合 Phison aiDAPTIV+ (支援 140B LLM on-prem fine-tuning) 與 GenAI Studio。
  - `AIR-420` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_11_r151c11.jpg)): Ryzen 7000/9000, 192GB DDR5, 28.6L 機殼支援雙 3.9-Slot GPU, 2000W Redundant PSU, 搭 GenAI Studio & Edge AI SDK。
  - `AIR-411` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_10_r151c1.jpg)): Bartlett Lake-S (65W), 支援 Intel Arc Pro B60, 17L 機殼內建 850W PSU。
  - `AIR-410` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_09_r117c11.jpg)): AMD Ryzen 8040 (39 TOPS), 1x Full-height GPU (NVIDIA/Qualcomm), 17L 850W PSU。
  - `AIR-355` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_08_r117c1.jpg)): Panther Lake + MXM Type-A (60W), 2x 10GbE + 2x 2.5GbE (TSN)。
  - `AIR-075` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_07_r83c10.jpg)): Jetson Thor (1 PFLOPS FP8 / 2 PFLOPS FP4), 4x 10GbE (Opt. PoE), 4x USB-C MIPI CSI-2 / GMSL。
  - `AIR-055` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_06_r82c1.jpg)): Qualcomm IQ9075M, 最高 8x GMSL2, 支援 Phison aiDAPTIV+ 與 DeviceOn。
  - `AIR-021` ([Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_04_r50c1.jpg)): Jetson Orin NX/Nano (157 TOPS), JetPack 6.2, 支援 4x GMSL2 與 aiDAPTIV+。
- **1H 2026 Edge AI Marketing Plan (`EI_slide_03_r20c27.jpg`)**：[View Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_03_r20c27.jpg) — 3 月 Digital Twin Campaign & 2026 Brochure、4 月 AIR-075 & AIR-055 PR、5 月台灣 Jetson Thor Webinar、8 月 AIR-540 PR。

---

## 11. 全部 107 張圖表與簡報完整索引（供 VLM 增量解析與原圖查詢）

### Sheet: ACL (2 slides)
- **slides_and_charts_ACL_ACL_slide_01_r37c1** (Row 37, Col 1, 1600x900): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ACL/ACL_slide_01_r37c1.png)
    # 2026 Embedded Marketing Organization（Effective 1st Oct.）
  
  **頂層：** Embedded Marketing — Steve Chang
  
  ## Marketing Team 1 — Edge Computing & ACG（Franny Yeh x 5）
  - **ACG**（Christina Chao）
    - ACG BG：MEB/IEM/Mission Critical/ ESS — Christina Chao
    - Gaming Sector — Franny Yeh*
  - **ECG**（Cindy Liu）
    - Arm Computing（Qualcomm, ARM）— Arm Computing — Jean Chang
    - Arm Computing（MTK, NXP）— Arm/AIMB — Grace Lin
    - X86 New Platform & AMD — SOM/ESBC — Emily Hsieh
    - AS&R & BESS/EV — Infra, EA — Cindy Liu
  
  ## Marketing Team 2 — Edge AI/SW, ISG2 & IPMG（Crystal Hsu x 6）
  - **ISG2**（Lina Liu）
    - Edge Systems & Intel — ARK/EPC — Lina Liu
    - Edge AI Systems — AIR/DS — Kimmy Yip
  - **IPMG**（Pamela Huang）
    - IPMG & IDS BU — IDS/ITD/SQ — Pamela Huang
    - Edge Connectivity — AIW/EAI/CAM — TBH
  - **Edge AI & SW**（Rachel Hung）
    - Edge AI Solutions & NVIDIA — Edge AI Solutions — Rachel Hung
    - Edge SW & Security — SW Services/Distribution — Shelly Tung
  
  ## On-line Marketing — Embedded Sector（Franny Yeh* x 2）
  - On-line marketing Embedded Sector — HsiaoYu Li
  
  > 備註：圖中標註 `*` 者（Franny Yeh*）為兼責/跨團隊標記；`TBH` 表示該職位尚待補（To Be Hired）。本圖無產品型號、規格、MP/EOL 日期或價格趨勢資訊。
  <!-- VLM_DETAIL:slides_and_charts_ACL_ACL_slide_01_r37c1 -->
- **slides_and_charts_ACL_ACL_slide_02_r64c1** (Row 64, Col 1, 1908x1079): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ACL/ACL_slide_02_r64c1.png)
    # 2026 ECG Organization & Key Strategy（Advantech）
  
  ## 頂層與職能單位
  | 單位 / 職能 | 負責人 |
  |---|---|
  | Emb. Computing Group | Aaron Su |
  | Marketing | Crystal Hsu、Vicky CJ Chou |
  | SCM | Aling Juang |
  | HRBP | Max Yen |
  | BP&A | Chloe11 Chen |
  | New Technology Development ★ | *James Wang |
  
  ## SBU 產品線與負責人
  | 產品線 / 單位 | 負責人 | 備註 |
  |---|---|---|
  | AIMB | Irene Wu | |
  | ESBC | James Wang | |
  | SOM | Andrea Lin | |
  | Arm Computing ★ | *Aaron Su | BU 層級 |
  | Emb. DTOS | Raymond Hsing | |
  | AS&R | Cadie Chou | |
  | WISE-Edge+ ★ | Joe Chen | |
  | RISC-HQ | Andrea Lin | 隸屬 Arm Computing |
  | DTOS-HQ | — | |
  | Robot & Drone | — | 隸屬 AS&R |
  | BDM | Stephen Liu | 隸屬 AS&R |
  | SOM / Arm Special Force Team | Johnny Liang | 虛擬功能 |
  | Medical ★ | — | 虛擬功能（紅框 New Plan） |
  
  ## Embedded CN（BU，含 New Plan 標記 ★）
  | 單位 | 負責人 / 備註 |
  |---|---|
  | Embedded CN ★ | 含 SIMB（長春 +1）、RISC-CN、DTOS-CN |
  | SIMB | 長春 +1 |
  | RISC-CN | Hanfei Zhang (CH) |
  | DTOS-CN | — |
  
  ## 平台 / 職能單位
  | 單位 | 負責人 |
  |---|---|
  | WEDA Implementation ★ | *Aaron Su |
  | Emb Design in Platform AE | Chesung Liu |
  | AS&R AE | Jackch Lin |
  | AIM-Linux TSU | Charles Huang |
  | BIOS | Jackie Wang |
  | DQA | Jackie Wang |
  | Software RD | Louis Lu |
  | Hardware RD | Able Yang、Alex Huang、Jacques Wu |
  | Layout/SI/PW | Kaiyuan Cheng |
  | ME/SE/Thermal | *Eric Liu |
  | SCM | Aling Juang |
  | IPDM | Emily Hsieh |
  
  ## Strategic Initiatives（五大策略）
  1. 擴大 **Arm Business** 投資
  2. 將 AS&R 業務延伸至 **Medical**
  3. Enable **Emb CN BU** 供中國市場
  4. 採用 **WEDA** 作為 Core ECG Competency
  5. 強化 **Multi-Technology Platform** 管理
  
  ## 重要日期
  - **2026 年 8 月 1 日**：System PDs 整併入 **ISG2**
  
  ## 圖例（Layer 定義）
  - **BG**（深藍）：事業群
  - **BU**（淺藍）：事業單位
  - **PD**（米黃）：產品線
  - **Product Line**（白底黑框）
  - **Virtual Function**（虛線框）：虛擬功能
  - **New Plan**（紅色虛線/紅框 + ★）：新計畫／重點標記
  <!-- VLM_DETAIL:slides_and_charts_ACL_ACL_slide_02_r64c1 -->

### Sheet: NEWs (2 slides)
- **slides_and_charts_NEWs_NEWs_slide_01_r6c7** (Row 6, Col 7, 1260x663): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/NEWs/NEWs_slide_01_r6c7.png)
    ## E Glass Price Trend（單位：%）
  
  ### 終點價格標註（26-Mar）
  - 1080 E：239
  - 1067 E：215
  - 1027 E：209
  - 2116 E：203
  - 1037 E：192
  - 1035 E：175
  - 7628 E：160
  
  ### 完整價格指數表（基準 24-Jan = 100）
  
  | Glass | 24-Jan | 24-Feb | 24-Mar | 24-Apr | 24-May | 24-Jun | 24-Jul | 24-Aug | 24-Sep | 24-Oct | 24-Nov | 24-Dec | 25-Jan | 25-Feb | 25-Mar | 25-Apr | 25-May | 25-Jun | 25-Jul | 25-Aug | 25-Sep | 25-Oct | 25-Nov | 25-Dec | 26-Jan | 26-Feb | 26-Mar |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | 1080 E | 100 | 100 | 98 | 98 | 105 | 111 | 115 | 115 | 115 | 115 | 115 | 115 | 116 | 116 | 123 | 123 | 126 | 126 | 126 | 126 | 126 | 130 | 138 | 152 | 172 | 192 | 216 | 239 |
  | 1067 E | 100 | 100 | 100 | 100 | 103 | 106 | 108 | 108 | 108 | 108 | 108 | 108 | 110 | 110 | 113 | 113 | 115 | 115 | 118 | 119 | 124 | 131 | 143 | 160 | 176 | 196 | 215 |
  | 1027 E | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 102 | 102 | 102 | 102 | 102 | 102 | 102 | 114 | 114 | 143 | 176 | 193 | 209 |
  | 2116 E | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 102 | 102 | 106 | 106 | 106 | 107 | 107 | 107 | 112 | 112 | 112 | 157 | 203 |
  | 1037 E | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 101 | 101 | 101 | 101 | 101 | 101 | 101 | 101 | 113 | 113 | 142 | 142 | 192 | 192 |
  | 1035 E | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 105 | 105 | 108 | 118 | 118 | 129 | 129 | 175 | 175 |
  | 7628 E | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 107 | 107 | 107 | 109 | 109 | 109 | 115 | 115 | 115 | 115 | 131 | 160 |
  
  ### 趨勢重點
  - 整體走勢：24 年上半年小幅波動後持平，自 25 年下半年（約 25-Sep 起）至 26 年出現明顯加速上漲。
  - 漲幅最高：1080 E（100 → 239，+139%），其次 1067 E（+115%）。
  - 漲幅最低：7628 E（100 → 160，+60%）。
  - 2116 E 與 1035 E 在 26-Feb/26-Mar 出現跳升（2116 E：112→157→203；1035 E：129→175）。
  - 1027 E 於 25-Nov 起快速拉升（114→143→176→193→209）。
  <!-- VLM_DETAIL:slides_and_charts_NEWs_NEWs_slide_01_r6c7 -->
- **slides_and_charts_NEWs_NEWs_slide_02_r19c7** (Row 19, Col 7, 969x474): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/NEWs/NEWs_slide_02_r19c7.png)
    ## LME Copper Official Prices graph（倫敦金屬交易所銅官方價格）
  
  ### 圖表設定
  - **圖例**：Bid（藍眼圖示）、Offer（紅眼圖示）
  - **Y 軸**：$/US per tonne（美元／公噸），刻度範圍 7,334.5 ～ 15,034.5
  - **X 軸**：Date，範圍 31/12/2024 ～ 11/09/2026
  
  ### 價格趨勢關鍵節點（約略值，USD/tonne）
  | 期間 | 趨勢 | 約略價位 |
  |---|---|---|
  | 2024/12 ～ 2025/02 | 起漲 | 7,334 → ~8,000 |
  | 2025/03 ～ 2025/04 | 小高點後急跌 | 高點 ~8,800，回落至 ~7,334（低點） |
  | 2025/04 ～ 2025/09 | 緩步盤升 | ~7,500 → ~9,000 |
  | 2025/09 ～ 2025/12 | 明顯拉升 | ~9,000 → ~11,000 |
  | 2025/12 ～ 2026/01 | 跳漲至高原 | ~12,500～13,500（高點 ~13,500） |
  | 2026/02 ～ 2026/03 | 回檔 | 回落至 ~11,000～11,500 |
  | 2026/04 ～ 2026/06 | 再創高 | ~13,000～14,000 |
  | 2026/07 ～ 2026/08 | 中段回檔 | ~12,500～13,000 |
  | 2026/08 ～ 2026/09 | 衝頂後高檔震盪 | 最高 ~14,800～15,000，收於 ~14,500 |
  
  ### 重點摘要
  - **整體趨勢**：由 2024 年底約 7,334 USD/tonne 上行至 2026 年 9 月約 14,500～15,000 USD/tonne，**漲幅約翻倍**。
  - **低點**：約 7,334.5（2024/12 起點與 2025/04 回落處）。
  - **高點**：約 14,800～15,034.5（2026/08 附近）。
  - **主要跳升段**：2025/09～2025/12（9,000→13,000）。
  - **主要回檔段**：2025/04、2026/02～03、2026/07。
  
  > 註：此圖僅為銅價走勢，無產品型號、MP/EOL/Phase-in、替代型號或組織人名等資訊。
  <!-- VLM_DETAIL:slides_and_charts_NEWs_NEWs_slide_02_r19c7 -->

### Sheet: PLT (9 slides)
- **slides_and_charts_PLT_PLT_slide_01_r1c1** (Row 1, Col 1, 231x120): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_01_r1c1.png)
    # Advantech Edge AI Solutions
  
  ## 標題與合作夥伴
  - **主標題**：Advantech Edge AI Solutions
  - **運算平台**：Powered by NVIDIA® Jetson T4000™
  - **品牌**：Advantech（左側 logo）
  
  ## 核心效能宣示
  - **Delivering up to 1200 TFLOPS to power Physical AI**（最高提供 1200 TFLOPS 運算能力，驅動 Physical AI）
  
  ## 三大應用領域（左→右）
  | 應用領域 | 產品/方案標示 |
  |---|---|
  | **Medical**（醫療） | Edge AI |
  | **Edge LLM/VLM**（邊緣大型語言/視覺語言模型） | GenAI Studio |
  | **Robotics**（機器人） | Robotic |
  
  ## 備註
  - 本頁為產品總覽/標題頁，未含具體型號編號、MP/EOL/Phase-in 日期、價格或組織人名等詳細規格資訊。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_01_r1c1 -->
- **slides_and_charts_PLT_PLT_slide_02_r35c1** (Row 35, Col 1, 1887x1056): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_02_r35c1.png)
    # Heterogeneous Computing Platform Trend（異質運算平台趨勢）
  
  ## 軸線與分類定義
  - **Y 軸（AI Perf.）**：刻度 1000 / 100 / 10
  - **X 軸（CPU Perf.）**：Entry/Task-Oriented → Mainstream/General Purpose → Workstation/Microserver
  - **頂部定位帶**：AI Focused ｜ Computing Balance ｜ High Core Count
  - **瓦數帶**：100W (Desktop & Server) ｜ 30W (Mobile) ｜ 15W
  - **斜線趨勢標註**：Emb. AI / On-Device AI ｜ Post-Training / Edge Inf. Server
  
  ## 廠商圖例
  | 顏色 | 廠商 |
  |---|---|
  | 藍 | Intel |
  | 紫藍 | Qualcomm |
  | 黃 | NXP |
  | 綠 | NVIDIA |
  | 黑/灰 | AMD |
  
  ## 產品節點（依 AI 效能排序）
  | 產品型號 | 廠商 | AI 效能 | X 軸分類 |
  |---|---|---|---|
  | Jetson Thor™ | NVIDIA | 300~517 FP8 | AI Focused |
  | Intel Next | Intel | （Next-gen，未標數值） | Computing Balance |
  | AMD Next | AMD | （Next-gen，未標數值） | Computing Balance |
  | Intel® Core™ Ultra X 300 | Intel | 180 TOPS | Computing Balance |
  | AMD Ryzen™ AI Embedded X100 | AMD | 126 TOPS | Computing Balance |
  | Jetson Orin™ | NVIDIA | 138 TOPS | AI Focused |
  | Dragonwing IQ9075 | Qualcomm | 100 TOPS | Entry/Task-Oriented |
  | Intel® Core™ Ultra 300 | Intel | 90 TOPS | Mainstream/General Purpose |
  | AMD Ryzen™ AI Embedded P100 | AMD | 80 TOPS | Mainstream/General Purpose |
  | Intel® Core™ Ultra LGA | Intel | （未標數值） | Workstation/Microserver |
  | AMD Ryzen™ AI 400 | AMD | 50 TOPS | Workstation/Microserver |
  | Dragonwing IQ8275 | Qualcomm | 40 TOPS | Entry/Task-Oriented |
  | Intel® Core™ Series 3 | Intel | 40 TOPS | Mainstream/General Purpose |
  | AMD Ryzen™ Embedded 8000 | AMD | 16 TOPS | Mainstream/General Purpose |
  | Dragonwing Q6 | Qualcomm | 12 TOPS | Entry/Task-Oriented |
  | AMD Ryzen™ 7000/9000 | AMD | （未標數值） | Workstation/Microserver |
  | i.MX 95 | NXP | 2 TOPS | Entry/Task-Oriented |
  | Intel® Core™ LGA | Intel | （未標數值） | Workstation/Microserver |
  | i.MX 93 | NXP | 0.5 TOPS | Entry/Task-Oriented |
  | Intel Atom® | Intel | （未標數值） | Entry/Task-Oriented |
  
  ## 腳註
  - *AI capacity refer to vendors' official data in dense. INT8 if it's not mentioned specifically.*（AI 算力引用廠商官方 dense 數據；未特別標註者為 INT8）
  
  > 備註：此圖未提供 MP/EOL/Phase-in 日期、價格趨勢、替代型號或組織人名欄位。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_02_r35c1 -->
- **slides_and_charts_PLT_PLT_slide_03_r69c1** (Row 69, Col 1, 1650x1031): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_03_r69c1.png)
    # Intel-Based Product Developing Plan
  
  ## 平台總覽
  
  | 平台分類 | 平台/處理器 |
  |---|---|
  | HPC | ICL → GRR (Grand Ridge) / GNR (Granite Rapid-D) |
  | Desktop/LGA | Nova Lake-S |
  | Mobile/BGA | Panther Lake-H |
  | Mobile/BGA | Wildcat Lake |
  | Low Power | Alder Lake-N / Amston Lake / Twin Lake |
  
  ## HPC 平台
  
  | 形式 | 型號 | 平台/備註 |
  |---|---|---|
  | COMe | SOM-5993 | LCC |
  | COM-HPC | SOM-D580 | HCC |
  | COMe | SOM-5994 | Grand Ridge（由左列過渡箭頭指向） |
  | COM-HPC | TBD | Granite Rapid-D（灰色，未定） |
  
  ## Desktop/LGA（Nova Lake-S）
  
  | 形式 | 型號 | 備註 |
  |---|---|---|
  | mITX | AIMB-2711 | — |
  | mITX | AIMB-2811 | Q3'26 |
  | mATX | AIMB-5811 | Q3'26 |
  | 4" SBC | MIO-4372 | — |
  
  ## Mobile/BGA（Panther Lake-H）
  
  | 形式 | 型號 |
  |---|---|
  | mITX | AIMB-234 |
  | 3.5" SBC | MIO-5381 |
  | COM Express & COM-HPC | SOM-5886 / SOM-M250 / SOM-6886 |
  | Box PC | ARK-2252 / AIR-355 |
  | Signage | DS-281 |
  
  ## Mobile/BGA（Wildcat Lake）
  
  | 形式 | 型號 | 備註 |
  |---|---|---|
  | mITX | AIMB-2110 | Q3'26 |
  | 3.5" & Pico-ITX SBC | MIO-5356 / MIO-2376 | MIO-2376 標 Q3'26 |
  | COM Express & SMARC | SOM-2534 / SOM-6534 / SOM-7534 | SOM-6534、SOM-7534 標 Q3'26 |
  | Box PC | ARK-1252 | — |
  
  ## Low Power（Alder Lake-N / Amston Lake / Twin Lake）
  
  | 形式 | 型號 |
  |---|---|
  | mITX | AIMB-219 |
  | 3.5" & Pico-ITX SBC | MIO-5854 / MIO-5154 / MIO-5354 / MIO-2364 |
  | COM Express & SMARC | SOM-6833 / SOM-2533 |
  | Box PC | ARK-1222 |
  
  ## 備註
  - 圖中 **Q3'26** 標記代表該型號之開發/上市時間點。
  - HPC 平台紫色箭頭表示由 COMe/COM-HPC（LCC/HCC）過渡至 **Grand Ridge**，後續 **Granite Rapid-D** 之 COM-HPC 型號仍為 **TBD**。
  - 灰色底框（COM-HPC TBD）代表尚未定案之產品。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_03_r69c1 -->
- **slides_and_charts_PLT_PLT_slide_04_r105c1** (Row 105, Col 1, 1898x1036): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_04_r105c1.png)
    # AMD-Based Product Developing Plan
  
  ## 一、平台與 CPU 世代對應
  
  ### AMD Ryzen Embedded（左側）
  | 平台分類 | CPU 世代 |
  |---|---|
  | Desktop/LGA | Ryzen 9000 |
  | Mobile AI WS | X100 |
  | Mobile/BGA | P100 |
  | Mobile/BGA | R8000 |
  | Entry | R2000 |
  
  ### AMD EPYC Embedded（右側）
  | 平台分類 | CPU 世代 |
  |---|---|
  | Desktop/LGA | EPYC 8004 → 9006-S8 |
  | WS/LGA | EPYC 4005 |
  | High Range/BGA | EPYC 3006 |
  | Mid. Range/BGA | EPYC 2005 |
  | Entry/BGA | EPYC 1005 |
  
  ## 二、產品線與型號（Form Factor）
  
  | 平台 | Form Factor | 型號 |
  |---|---|---|
  | Desktop/LGA (Ryzen 9000) | uATX | AIMB-523 |
  | Desktop/LGA (Ryzen 9000) | Box PC | AIR-420 |
  | Desktop/LGA (Ryzen 9000) | COM-HPC | SOM-E782 (TBU) |
  | Desktop/LGA (EPYC) | Box PC | AIR-540 |
  | Desktop/LGA (EPYC) | COM-HPC | SOM-E781 |
  | Desktop/LGA (EPYC) | uATX | AIMB-593 |
  | Mobile AI WS (X100) | 4" SBC | MIO-4371 (TBU) |
  | Mobile AI WS (X100) | Box PC | ACK-4371 (TBU) |
  | Mobile AI WS (EPYC) | Box PC | AIR-420 |
  | Mobile AI WS (EPYC) | uATX | AIMB-523E |
  | Mobile/BGA (P100) | mITX | AIMB-2211 |
  | Mobile/BGA (P100) | 3.5" SBC | MIO-5380 |
  | Mobile/BGA (P100) | COM Express | SOM-6874 |
  | Mobile/BGA (P100) | Box PC | ACK-5380 |
  | Mobile/BGA (R8000) | mITX | AIMB-2210 |
  | Mobile/BGA (R8000) | COM Express | SOM-6873 |
  | Mobile/BGA (R8000) | Box PC | ARK-3535 / EPC-B2210N / EPC-T4210 / AIR-410 |
  | Entry (R2000) | mITX | AIMB-228R |
  | Entry (R2000) | COM Express | SOM-5871 |
  | Entry (R2000) | Signage | DS-351 / DS-084 |
  | Entry (R2000) | Signage | DS-354 / DS-054 |
  
  ## 三、時間軸 / 開發里程碑
  
  | 時間點 | 事件 | 關聯產品/平台 |
  |---|---|---|
  | Q2 | Early Design Program | Mobile AI WS (X100)：MIO-4371、ACK-4371 |
  | Q3 | Venice SP8 Early Design | COM-HPC SOM-E782 (TBU) |
  | Q4 | Rushmore Planning | High Range/BGA (EPYC 3006) |
  | Q4 EA | Entry/BGA | EPYC 1005 |
  
  ## 四、備註
  - **TBU** = To Be Updated（型號待定），出現在 SOM-E782、MIO-4371、ACK-4371。
  - **替代/升級路徑**：EPYC 8004 → 9006-S8（Desktop/LGA）。
  - 圖中未提供價格、百分比趨勢、MP/EOL 日期與組織人名。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_04_r105c1 -->
- **slides_and_charts_PLT_PLT_slide_05_r137c1** (Row 137, Col 1, 1874x1064): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_05_r137c1.png)
    # WEDA：WISE-Edge Developer Architecture
  
  **副標：** Edge to Cloud Orchestration Accelerating Edge AI Deployment（邊端到雲端編排，加速 Edge AI 部署）
  
  ---
  
  ## 三大核心服務層
  
  | 服務層 | 關鍵能力 |
  |---|---|
  | **WEDA SaaS Service** | API-Centric AIoT-Ready Edge-Cloud Infra；Data & Device Management；AI Model & Container Orchestration |
  | **Advantech Container Catalog** | Advantech HW ready；Cross-Silicon Support；Ready-to-Dev Edge CV / LLM / VLM Containers |
  | **WEDA-Ready Linux Service** | Digital Twin Ready；Edge Management Ready；AI Workload Foundation |
  
  ---
  
  ## 右側價值主張
  
  - **Build Edge AI faster** — from zero to one
  - **Scale seamlessly** — from cloud to every edge
  - **Evolve continuously** — from data to model
  
  ---
  
  ## 架構分層（左側圖示）
  
  ### Cloud 層 — WEDA Cloud
  - **UI 層：** Data & Device Management UI；Domain-Focused UI
  - **Enablers (Toolkit & Utilities)：** Provisioning Service、AI Agent Development、Opensource UI Boilerplate、Protocols Module
  - **WEDA Core (API Centric Services)：** Data Management、AI Model Management、Container Management、Device Management
  
  ### Edge 層 — WEDA Edge
  - **底層 OS：** WEDA-Ready Linux
  - **WEDA Node (Device Management Agent)：** Data Agent、Remote Management、Container / AI Model Mgmt.、Digital Twin
  - **Enablers (Toolkit & Utilities)：** Ready-to-Dev Containers、Device Library (Open Source)、WEDA Sub Node (Open Source)、Protocols Module
  - **上層目錄：** Advantech Container Catalog
  
  ---
  
  ## 第三方方案 / 應用（3rd Party）
  
  - **3rd Party Solutions（雲端）：** NVIDIA Omniverse、Edge Impulse
  - **3rd Party Edge Apps（邊緣）：** Edge AI SDK、CLIKA
  
  ---
  
  ## 合作夥伴 / 矽智財支援（底部 Logo）
  
  - AMD
  - Intel
  - NVIDIA
  - Qualcomm
  - Canonical
  
  ---
  
  ## 硬體示意（右下）
  
  - 嵌入式主機板 + 邊緣運算系統箱（Advantech HW 實體參考）
  
  > 備註：本圖未提供 MP/EOL/Phase-in 日期、價格數字、替代型號與組織人名。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_05_r137c1 -->
- **slides_and_charts_PLT_PLT_slide_06_r175c1** (Row 175, Col 1, 1676x1031): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_06_r175c1.png)
    # WEDA-Ready Linux — Enabling Edge AI from Silicon to Solution
  
  **品牌/認證：** Advantech WEDA
  
  ## 平台與產品型號對照
  
  | 平台 (Silicon) | 產品型號 |
  |---|---|
  | **AMD** Ryzen Embedded | MIO-5380、AIMB-2211、SOM-6874 |
  | **Qualcomm** Dragonwing IQ9 | AIR-055、AFE-A503、ASR-A503、AOM-6741 |
  | **NVIDIA** Jetson AGX Thor™ | AIR-075、AFE-A702、ASR-A702、AIMB-294 |
  | **Intel** Core™ Ultra Series 3 | AIR-355、ARK-2252、DS-281、DS-087、SOM-M250、MIO-5381、AIMB-234、SOM-5886、SOM-6886 |
  
  ## 備註
  - 圖中未提供價格、MP/EOL/Phase-in 日期、百分比趨勢、替代型號或組織人名資訊。
  - 型號前綴慣例：AIR/AFE/ASR/AOM 多見於 Qualcomm 與 NVIDIA 平台；MIO/AIMB/SOM 為模組/主機板類；ARK/DS 見於 Intel 平台。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_06_r175c1 -->
- **slides_and_charts_PLT_PLT_slide_07_r213c1** (Row 213, Col 1, 1647x788): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_07_r213c1.png)
    # ECG Platform Development Trend（邊緣運算平台開發趨勢）
  
  ## 一、三大平台定位
  
  | 平台 | 關鍵特徵 | 應用場景 |
  |---|---|---|
  | **Edge AI Workstation** | 高 CPU & GPU 運算能力；可考慮獨立 GPU 擴充卡；高記憶體容量與頻寬；嵌入式特性、高頻寬通訊 | Surgical（外科）、AOI 等 |
  | **Physical AI** | 低延遲與通訊 I/O；低功耗 Edge AI 搭配良好 GPU/NPU；嵌入式擷取/相機介面；調度 FPGA & MPU/MCU | Humanoid（人形機器人）、AMR 等 |
  | **Edge AI Computing** | Arm-base 優於 x86 平台；輕量 AI、領域所需 AI；通用嵌入式 | 工業機器人、無人機、運輸、醫療、零售 |
  
  ## 二、Edge AI Workstation 記憶體架構
  
  - **記憶體通道/位寬**：4-CH, 256-bit
  - **記憶體容量**：Max. >96GB；上標 128GB
  - **記憶體顆粒**：LPDDR5 / LPDDR5X
  - **架構特色**：Higher-throughput memory bandwidth；Scalable GPU shared memory architecture
  - **擴充**：+ Discrete Accelerators（獨立加速器）
  
  ## 三、Physical AI 介面與運算
  
  - **影像/感測介面**：MIPI/GMSL（low latency, uncompressed）
  - **控制/通訊介面**：EtherCAT, CAN, SPE, 10GbE（low latency control & comm.）
  - **特殊運算**：FPGA & MCU for special purpose（例：FuSa 功能安全）
  - **Real-time Enhancement 重點**：
    - Embedded MCU or Safety Island
    - Higher LPDDR bandwidth (onboard)
    - Heterogeneous computing（異質運算）
  
  ## 四、Edge AI Computing 平台移轉與核心
  
  - **趨勢**：X86 (Atom) → ARM（Arrow 箭頭指向 ARM）
  - **核心與供應商對照**：
  
  | CPU 核心 | 供應商 |
  |---|---|
  | Cortex-A7x | Qualcomm |
  | Cortex-A5x | NXP |
  | Cortex-A3x | NXP |
  
  - **架構**：ARM 搭配 AI 加速（AI 標註）
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_07_r213c1 -->
- **slides_and_charts_PLT_PLT_slide_08_r238c1** (Row 238, Col 1, 1638x842): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_08_r238c1.png)
    # From Edge AI, Physical AI, to Embodied Intelligence
  
  ## 分層架構總覽
  
  | 層級 | 功能定位 | 應用/技術 | 右側對應 AI 層級 |
  |---|---|---|---|
  | **Cognitive Brain** | Reasoning | Agentic AI & LLM/VLM；Prefill & KV Cache (GPU, UMA)；Multi-Agent (Multi-core CPU)；WFM & Simulation | Agentic AI |
  | **Cerebellum** | Coordination | VLA；Robot Foundation Model；Decode (memory throughput)；Low-latency RT (high CPU Freq.) | Embodied AI / Physical AI |
  | **Spine** | Reflex | Computer Vision；Low latency (zero-copy)；Synchronization；Control & Communication | Edge AI / CV |
  | **Hard Real-time Control** | — | Safety Island；Sensor Hub & Fusion | Real-Time Control |
  
  ---
  
  ## Cognitive Brain - Reasoning（Agentic AI & LLM/VLM）
  
  | 產品組合 | 規格 |
  |---|---|
  | **IGX Thor T5000/T7000** + **RTX Pro 6000 6000 Max-Q / RTX Pro 5000** | LPD5 128GB + GDDR7 96GB；273GB/s + 1,792GB/s；2,070 + 3,511 TFLOPS Sparse FP4 |
  | **AMD X100** + **FPGA** | LPDDR5x 273GB/s；Max. 128GB (192GB)；126 TOPS GPU+NPU |
  | **Intel Razor Lake-AX ('28)** | LPDDR5x 341GB/s；Max. 128GB；600 TOPS GPU+NPU |
  
  ## Cerebellum - Coordination（VLA / Robot Foundation Model）
  
  | 產品組合 | 規格 |
  |---|---|
  | **AGX Thor T5000/T4000** + **Holoscan** | — |
  | **Intel PTL** / **AMD P100** | — |
  | **Dragonwing IQ10** | LPDDR5x 270GB/s；Max. 64GB；700 TOPS Sparse |
  | **IGX Thor T3000 / Thor AGX T2000** + **Holoscan** | — |
  | **Intel NVL** + **Intel Crescent Island** | — |
  
  ## Spine - Reflex（Computer Vision）
  
  | 產品 | 備註 |
  |---|---|
  | **Intel Wildcat Lake** | — |
  | **Dragonwing Q6** | — |
  | **Dragonwing CQ-8750** | — |
  | **Dragonwing IQ8** | — |
  | **Intel Moon Lake ('28)** | — |
  
  ## Hard Real-time Control（Safety Island / Sensor Hub & Fusion）
  
  | 產品 |
  |---|
  | **NXP i.MX952** |
  | **NXP i.MX937** |
  | **Dragonwing IQ2** |
  
  ---
  
  ## 備註
  - 年份標註僅見 **Intel Razor Lake-AX ('28)** 與 **Intel Moon Lake ('28)**。
  - 「+」符號代表產品搭配組合（如 SoC + 加速器/FPGA/Holoscan）。
  - 圖中未提供價格、百分比趨勢或 MP/EOL 日期欄位。
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_08_r238c1 -->
- **slides_and_charts_PLT_PLT_slide_09_r266c1** (Row 266, Col 1, 1612x789): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/PLT/PLT_slide_09_r266c1.png)
    # Mainstream LLM/VLM/VLA Pipeline & Focus Resources
  
  **主軸主張**：Heterogeneous computing & UMA & High memory bandwidth，以驅動處理效能與 TTFT 效能。
  
  ## Gen AI Workflow 階段對應表
  
  | 階段 | Perceive | Reason-Prefill* | Reason-Decode | Act |
  |---|---|---|---|---|
  | **Care about（關注點）** | CPU processing performance, Low latency | GPU capacity, Low TTFT*, Memory size for KV cache | High memory throughput, Memory size & KV Cache | CPU processing performance, Low latency |
  | **Related function（相關功能）** | Heterogeneous computing | GPU & NPU Capacity & Memory size > High memory bandwidth | High memory bandwidth & Memory Size (UMA) | Heterogeneous computing |
  
  > 備註：Reason-Prefill 與 Reason-Decode 兩欄以橘色底標示，為資源聚焦重點（High memory bandwidth / UMA / KV Cache 相關）。
  
  ## Note 名詞定義
  
  - **Prefill phase**：初始計算階段，LLM 接收並處理完整 input prompt 以建立 context。
  - **TTFT (Time-To-First-Token)**：從使用者送出請求到第一個 output token 的延遲，為即時回應能力的關鍵指標。
  - **KV Cache**：動態記憶體，儲存已計算的 token state，消除冗餘計算以提升生成速度。
  
  ## 流程順序
  
  Perceive → Reason-Prefill* → Reason-Decode → Act →（後續輸出）
  <!-- VLM_DETAIL:slides_and_charts_PLT_PLT_slide_09_r266c1 -->

### Sheet: ESBC (9 slides)
- **slides_and_charts_ESBC_ESBC_slide_01_r15c1** (Row 15, Col 1, 1638x866): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_01_r15c1.png)
    ## ESBC New Product Overview in Q2 '26
  
  **圖例（階段狀態）**：EVT＝黃；DVT＝藍灰；PVT/MP＝綠。時間軸標記代表各階段目標季度。
  
  | 型號 | 尺寸 | 平台 / CPU | 關鍵規格 | 時程 (EVT / DVT / PVT-MP) | 狀態 |
  |---|---|---|---|---|---|
  | **ASR-D501** | 100x60mm | Qualcomm QCS6490 (Dragonwing) | 12 TOPs (Basic Navigation); 2xGbE, 2xUSB-C, 2xCANFD, 5xMIPI | Q4'25 / Q2'26 / Q3'26 | Available |
  | **ASR-A503** | 4" SBC | Qualcomm IQ-9075M (Dragonwing) | 100 TOPs (AMR solution); 4xGbE, 4xUSB3.2, CANFD, 8xGMSL | Q4'25 / Q2'26 / Q3'26 | Available |
  | **MIO-5356** | 3.5" SBC | Intel Wildcat Lake (Core 3/5/7) | HDMI2.1, USB4, ext.RTC, Ignition; 12-24V, -40~85°C, EdgeBMC | Q1'26 / Q2'26 / Q3'26 | Available |
  | **MIO-5380** | 3.5" SBC | AMD P100 (Ryzen AI), NPU 50 TOPs for AI | 2xHDMI, 2xUSB-C w/DP, 2xCANFD; 12-24V, -40~85C, MCIO, EdgeBMC | Q1'26 / Q2'26 / Q3'26 | Available |
  | **MIO-5381** | 3.5" SBC | Intel Panther Lake (Core Ultra S3) | 2xHDMI, USB4, MIPI-CSI, 2xCANFD; 12-24V, -40~85°C, EdgeBMC | Q2'26 / Q3'26 / Q4'26 | Coming Soon |
  | **MIO-2376** | 2.5" SBC | Intel Wildcat Lake (Core 3/5/7) | LPDDR5, UFS, 2xLAN, USB4 w/DP; -40~85°C, EdgeBMC | Q4'26 / Q1'27 / Q2'27 | Coming Soon |
  | **MIO-4371** | 4" SBC | AMD X100 (Ryzen AI), 16 Zen5 for Physical AI | LPDDR5, MIPI-CSI2, 2x USB4 w/DP; 12~24V, -40~85C, MCIO, EdgeBMC | Q1'27 / Q2'27 / Q3'27 | Coming Soon |
  | **MIO-5880** | 3.5" SBC | Intel Nova Lake-BGA/H (Core Ultra) | +200 TOPs for AI, CPU on rear side; 12~24V, EdgeBMC | Q1'27 / Q2'27 / Q3'27 | Coming Soon |
  
  **備註**
  - 平台供應商：Qualcomm Dragonwing（ASR-D501/A503）、Intel Core / Core Ultra（MIO-5356/5381/2376/5880）、AMD Ryzen AI（MIO-5380/4371）。
  - 上排四款（ASR-D501、ASR-A503、MIO-5356、MIO-5380）背景為藍色＝Available；下排 MIO-5381 為藍色但標記 Coming Soon，其餘三款（MIO-2376/4371/5880）背景灰色＝Planning/Developing 階段。
  - 所有型號皆標配 EdgeBMC；工作溫度多為 -40~85°C（MIO-5880 未標溫度）；輸入電壓多為 12-24V。
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_01_r15c1 -->
- **slides_and_charts_ESBC_ESBC_slide_02_r41c1** (Row 41, Col 1, 1601x863): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_02_r41c1.png)
    ## 產品基本資訊
  - **產品型號**：MIO-5355
  - **規格類型**：3.5" SBC
  - **定位**：Ready-to-Use and Power Efficient Edge AI solution for Smart Retail
  - **處理器平台**：Qualcomm QCS6490 / QCS5430（Dragonwing）
  - **Phase in**：2025 / Q4
  - **Longevity**：2036 / Q3
  - **作業系統支援**：Yocto Project、Windows、Ubuntu
  - **SKU 狀態**：MIT / MIC SKU are both MP w/ Yocto
  
  ## Product Update — Various OS support
  - Yocto BSP 為標準 P/N 預設內建
  - Windows on Arm (WoA) test image 已就緒；正式 WoA OS image 207 P/N 目標於 **this July** 發布
  - Ubuntu test image 已就緒；可透過 **BSP Launcher** 安裝
  - 目前 QCS6490 與未來 QCS5430 皆可支援 Windows on Arm (WoA)
  
  ## Lite SKU with reduced features
  - QCS6490 Lite SKU 目標於 **this July** 就緒
  - QCS5430 Lite SKU 處於 sample run and testing 階段
  
  ### Std. SKU vs. Lite SKU 差異
  | 項目 | Std. SKU | Lite SKU |
  |---|---|---|
  | Operating Temp. | -20~70C | 0~60C |
  | Storage | 128GB UFS | 64GB eMMC |
  | Feature reduced | 完整 | LAN2, COM3/4, LVDS/eDP, Audio, MIPI Camera support 減少 |
  | LPDDR5 | 8GB | 4GB |
  
  ## Applications
  - Automation - Robotics
  - Retail - Self Checkout
  - Surveillance & Smart Camera
  
  ## Materials
  - Product Page（QR Code）
  - eDM（QR Code）
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_02_r41c1 -->
- **slides_and_charts_ESBC_ESBC_slide_03_r70c1** (Row 70, Col 1, 1563x856): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_03_r70c1.png)
    ## MIO-5356 產品重點摘要
  
  ### 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | **MIO-5356** |
  | 規格 | 3.5" SBC |
  | 平台 | Intel Wildcat Lake，Core 3/5/7, Series 3 |
  | 定位 | The Next Gen Intel Core Series — Target for Transportation |
  | Phase in | **2026 / Q3** |
  | Longevity | **2036 / Q1** |
  | 供貨狀態 | Early sample is available；**MP in Sep.** |
  | 支援 OS/技術 | EdgeBMC、Windows、Ubuntu（圖示） |
  
  ### Features（規格亮點）
  - **NPU build-in, up to 18 TOPs**：整合 NPU 5.0，用於專屬、低功耗 AI 推論。
  - **External RTC for Accurate Time-Keeping**：RTC 模組於 **-40~85°C** 寬溫運作，適用戶外。
  - **Ignition design reserved**：保留 Ignition 功能設計，針對 Transportation 應用。
  - **CPU & GPU enhanced**：
    - 新世代處理器，最高 **6 cores**，混合 **2P + 4LPE**。
    - 最新 X*3 GPU 架構，針對 AI 最佳化，**Up to 18 TOPs**。
  - **USB4 for dGPU & USB PD 100W**：
    - 內建 USB4 可連接 MXM dGPU 用於 AI。
    - 支援 **PD 100W**，易於系統整合。
  - **EdgeBMC for OOB control**：Out-of-Band 管理，裝置當機或未上線時可遠端恢復系統。
  
  ### Applications（應用領域）
  - Medial（醫療）
  - Retail（零售）
  - Transportation（運輸）
  
  ### Materials（資源連結）
  - Product Page（QR Code）
  - Edge BMC（QR Code）
  
  > 備註：本簡報未含價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_03_r70c1 -->
- **slides_and_charts_ESBC_ESBC_slide_04_r101c1** (Row 101, Col 1, 1866x1009): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_04_r101c1.png)
    # MIO-5380 產品重點摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | MIO-5380 |
  | 規格 | 3.5" SBC |
  | 平台 | AMD Ryzen AI Embedded P100 series |
  | 定位 | 最新 AMD Embedded Ryzen，內建 AI 用於工廠自動化 |
  | 管理/OS 標識 | EdgeBMC、Windows、Ubuntu |
  | Phase in | 2026 / Q3 |
  | Longevity | 2036 / Q2 |
  | 供貨狀態 | Early sample is available. MP in Sep. |
  
  ## Features（功能特色）
  - **NPU build-in, up to 50 TOPs**：New NPU, XDNA2 engine，用於 AI inference
  - **MCIO (x4) with PCIe Gen.4 x4 extension**：4 lanes 高速 PCIe Gen.4 訊號延伸；*預留 2x 10GbE（指定 SoC SKU）
  - **USB4 for dGPU & USB PD 100W**：內建 USB4 可接 MXM dGPU 用於 AI；支援 PD 100W 易於系統整合
  - **CPU with Zen 5 Cores, up to 12 Cores**：次世代高效能 SoC，8 Dense + 4 Classic；次世代 GPU 升級至 New RDNA 3.5
  - **Extend Temperature Support**：-40~85°C 寬溫操作，適用戶外或強固型應用
  - **EdgeBMC for OOB control**：Out-of-Band management，裝置當機且停機時可遠端恢復系統
  
  ## Applications（應用）
  - Retail（零售）
  - Medical（醫療）
  - Automation（自動化）
  
  ## Materials（資源）
  - Product Page（QR Code）
  - Edge BMC（QR Code）
  
  > 備註：此簡報未含價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_04_r101c1 -->
- **slides_and_charts_ESBC_ESBC_slide_05_r132c1** (Row 132, Col 1, 1806x998): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_05_r132c1.png)
    ## MIO-5381 產品重點摘要
  
  ### 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | MIO-5381 |
  | 規格 | 3.5" SBC |
  | 狀態 | Coming Soon |
  | 定位 | 最新 Intel Panther Lake，Edge AI 高效能 |
  | Phase in | 2026 / Q4 |
  | Longevity | 2036 / Q1 |
  | Early Sample | 2025 年 8 月（Aug.） |
  | Target MP | 2025 年 11 月（Nov.） |
  
  ### 平台與處理器
  - **平台**：Intel Panther Lake-H / Core Ultra Series 3（Core Ultra 7 / 9 / 5）
  - **CPU**：up to 16 Cores；次世代處理器，混合架構 4P + 8E + 4LPE
  - **GPU**：40~120 TOPs；新 Xᵉ3 架構，較 ARL-H 提升 2x
  - **NPU**：up to 50 TOPs；內建 NPU 5.0（AI 用），較 ARL-H 提升 up to 3x 效能
  
  ### 關鍵 Features
  - **USB4 + PD 100W + MIPI 擴充**：USB4 提供 PCIe & USB 訊號 + Power Delivery，並經 MIPI-CSI 至擴充板
  - **EdgeBMC 帶外控制（OOB）**：Out-of-Band 管理，裝置當機或未上線時可遠端恢復系統
  - **寬溫支援**：-40~85°C 寬溫運轉，適用戶外或強固型應用
  
  ### Applications
  - Automated Optical Inspection（自動光學檢測）
  - Medical Image Analysis with AI（AI 醫學影像分析）
  - Intelligent Traffic Management（智慧交通管理）
  
  ### Materials / 連結
  - Product Page（QR Code）
  - Edge BMC（QR Code）
  
  > 備註：本投影片未含組織人名與價格/替代型號資訊。
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_05_r132c1 -->
- **slides_and_charts_ESBC_ESBC_slide_06_r163c1** (Row 163, Col 1, 1813x1008): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_06_r163c1.png)
    ## MIO-2376 產品重點摘要
  
  **產品定位**
  - 型號：**MIO-2376**
  - 規格：2.5" SBC（掌上型單板電腦）
  - 訴求：The palm-size 2.5" SBC for Rugged Mission Critical（強固型關鍵任務）
  - 狀態：**Coming Soon**
  
  **平台 / CPU**
  - 平台：Intel Wildcat Lake
  - CPU：Intel Core 3/5/7, Series 3
  - 核心數：up to **6 cores**，hybrid **2P + 4LPE**
  - GPU：最新 X3 GPU 架構，針對 AI 最佳化
  - NPU：內建 NPU 5.0，up to **18 TOPs**（低功耗 AI 推論）
  
  **時程（Life Cycle）**
  | 項目 | 時間 |
  |---|---|
  | Phase in | Est. Q2' 27 |
  | Longevity | 2036 / Q1 |
  | Kick-off | Q3（目標） |
  | MP（量產） | Q2' 27 |
  
  **Features**
  - **On-board LPDDR5 & UFS**：板載可靠設計，抗振動（Anti-vibration）
  - **NPU build-in, up to 18 TOPs**：整合 NPU 5.0，專屬低功耗 AI 推論
  - **CPU & GPU enhanced**：新世代處理器 up to 6 cores（2P+4LPE）；X3 GPU 架構，AI 最佳化，Up to 18 TOPS
  - **USB4 for dGPU & USB PD 100W**：內建 USB4 可達 MXM dGPU for AI；支援 PD 100W 易於系統整合
  - **EdgeBMC for OOB control**：Out-of-Band 遠端管理，裝置當機離線時可遠端復原系統
  - **Extend Temperature Support**：**-40~85°C** 寬溫操作，適用戶外或強固化
  
  **Applications**
  - Automation（自動化）
  - Retail – Smart Kiosk（零售智慧 kiosks）
  - Transportation（交通）
  
  **Materials / 資源**
  - Product Page：Coming Soon
  - Edge BMC：提供 QR Code
  - 支援 OS 圖示：Windows、Ubuntu（Linux）
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_06_r163c1 -->
- **slides_and_charts_ESBC_ESBC_slide_07_r195c1** (Row 195, Col 1, 1865x1064): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_07_r195c1.png)
    ## ESBC – Industrial Grade 產品路線圖
  
  ### 圖例
  - **狀態**：🟥 Available｜🟦 Developing｜⬜ Planning
  - **溫度範圍**：🟦 -20~70°C｜🟪 -20~80°C｜🟥 -40~85°C
  - **🌀 Fanless SKU**
  
  ---
  
  ### 4" SBC
  
  | 型號 | 狀態 | 溫度 | Fanless | 關鍵規格 | 上市 |
  |---|---|---|---|---|---|
  | **AFE-E420** | Available | -40~85°C | 🌀 | NXP i.MX93, Dual Arm Cortex-A55; LVDS or HDMI; 2xGbE, 3xUSB, 6xCOM, 4xCAN, 2xPLC; 4-CH RTD, 2x M.2 E-Key, B-Key; DC-in 12~24V | Now |
  | **ASR-A503** | Developing | -20~70°C | — | Qualcomm IQ9075M, up to 100TOPS; LPDDR5 up to 32GB, UFS up to 128GB; 4xGbE, 4xUSB, 2xCAN-FD, 16-bit DIO; 3x M.2 E/B/M-key, 8x GMSL (Opt.); DC-in 20~36V, -20~55°C | Q3'26 |
  | **MIO-4371** | Planning | -40~85°C | — | AMD X100, up to 16C, NPU 50 TOPs; LPDDR5 8000MT/s, Dual HDMI, eDP; 2x LAN, 2x USB4.0 w/DP, MIPI-CSI2; 4x M.2 E/B/M-key, MCIO (PCIe x4); DC-in 12~24V | Planning |
  
  ---
  
  ### 3.5" SBC
  
  | 型號 | 狀態 | 溫度 | Fanless | 關鍵規格 | 上市 |
  |---|---|---|---|---|---|
  | **MIO-5375** | Available | -40~85°C | 🌀 | Intel 11th Gen. Tiger Lake-UP3; LVDS/eDP, HDMI2.0, DP1.4, Type-C; Dual GbE, USB3.2, Type-C, TPM; M.2 E-Key & B-Key & M-Key NVMe; MIOe 4 PCIe1 (x2/x4), DC 12-24V | Now |
  | **MIO-5377/R** | Available | -40~85°C | 🌀 | Intel ADL/RPL-P/U up to 6C+8c; LVDS, HDMI 2.0, DP 1.4, Type-C alt.; 2x GbE (TSN), 8x USB (1x USB4), CAN; M.2 E-Key & B-Key & M-Key for NVMe; DC-in 12~24V | Now |
  | **AFE-R360/ASR-A502** | Available | -40~85°C | 🌀 | Intel Core Ultra, MTL/ARL-U/H; DP1.4, 2x USB type C (Alt. mode); 3x LAN, 2x USB3.2, 1x USB4 for eGPU; MIPI CSI, 2x CAN-FD, 4x M.2 Slot; DC-in 12~24V | Now |
  | **MIO-5380** | Developing | -40~85°C | 🌀 | AMD V4000, NPU up to 50TOPS; eDP, 2x HDMI 2.0, 2xUSB-C (w/DP); 1x USB4, 1x USB3.2 w/PD, 2x CANFD; 4x M.2 E/B/M-key, MCIO, EdgeBMC; DC-in 12~24V | Q3'26 |
  | **MIO-5381** | Developing | -40~85°C | 🌀 | Intel Panther Lake, NPU up to 50TOPS; eDP, 2xHDMI 2.1, 2xUSB-C (w/DP+PD); 1x USB4, 3x USB3.2, 2x CANFD, MIPI; 4x M.2 E/B/M-key, MCIO, EdgeBMC; DC-in 12~24V | Q4'26 |
  | **AFE-E350** | Available | -40~85°C | 🌀 | Intel Elkhart Lake x6000E; LVDS, HDMI2.0, DP1.4 4K; 3 GbE (opt. PoE), USB3.2 ext. & int.; CAN-FD, UART, DIO, M.2 E/B/M-key; DC-in 12-24V, EdgeBMC | Now |
  | **MIO-5354** | Available | -40~85°C | 🌀 | Intel Amston Lake, up to 8 cores; LVDS, HDMI2.0, DP1.4 up to 4K2K; 2x GbE(TSN, PoE), USB3.2 (ext. & int.); 4x UART, 2x CAN-FD, 3x M.2, TPM; DC-in 12~24V, EdgeBMC | Now |
  | **MIO-5355** | Available | -20~70°C | 🌀 | Qualcomm QCS6490/5430, NPU; Onboard 8GB LPDDR5, UFS/eMMC; LVDS (opt. eDP), HDMI; 2x GbE, 6x USB, 4x COM, 2x MIPI; 3x M.2 E/B/M-key, DC-in 12V, -20~70°C | Now |
  | **MIO-5356** | Developing | -40~85°C | 🌀 | Intel Wildcat Lake, NPU up to 18TOPS; LVDS/eDP, HDMI 2.1, 2xUSB-C (w/DP); 1x USB4, 1x USB3.2 w/PD, 2x CANFD; 3x M.2 E/B/M-key, RTC, EdgeBMC; DC-in 12~24V | Q3'26 |
  
  ---
  
  ### Pico-ITX
  
  | 型號 | 狀態 | 溫度 | Fanless | 關鍵規格 | 上市 |
  |---|---|---|---|---|---|
  | **MIO-2375** | Available | -40~85°C | — | Intel 11th Gen. Tiger Lake-UP3; Onboard LPDDR4x up to 32G IBECC; Dual GbE, 2x USB3.2, UART, GPIO; M.2 E-Key, B/M-Key w/SIM; DC-in 12V, TPM | Now |
  | **MIO-2363** | Available | -40~85°C | 🌀 | Intel Elkhart Lake Atom/Celeron; Onboard LPDDR4x 4/8GB & eMMC; LVDS, HDMI, 2xGbE, USB, UART, GPIO; M.2 E-key, B/M-Key (PCIe/SATA); DC-in 12~24V | Now |
  | **MIO-2376** | Planning | -40~85°C | — | Intel Wildcat Lake, NPU up to 18TOPS; LPDDR5, UFS, Type-C w/ DP, eDP; 2x LAN opt. PoE, USB3 w/DP, CANFD; M.2 E-key 2230, M-key 3052/3042; DC-in 12V,
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_07_r195c1 -->
- **slides_and_charts_ESBC_ESBC_slide_08_r230c1** (Row 230, Col 1, 1861x1038): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_08_r230c1.png)
    ## ESBC – Commercial Grade 產品路線圖
  
  ### 圖例
  - **狀態色**：Available（深紅）／Developing（藍）／Planning（灰）
  - **溫度範圍**：藍 = -20~70°C；洋紅 = -20~80°C；紅 = -40~85°C
  - **Fanless SKU**：風扇圖示標記
  
  ### 4" SBC
  | 型號 | 狀態 | 時間軸 | 關鍵規格 |
  |---|---|---|---|
  | MIO-4370 | Available | Now Available | Intel ADL/RPL-S Hybrid 8C+16c 35W；eDP, HDMI1.4 x2；Dual 2.5G w/TSN, USB3.2, UART, CA；3x M.2 E/B/M-key NVMe, Intel VMD；DC-in 12V, 0~60°C |
  | MIO-4372 | Planning | 2027 | Intel Nova Lake-S, LGA；**Dual HDMI 4K@60, eDP, PCIe x8 Gen.4**；Dual GbE, **USB4.0**, UART, CAN, ccTalk；M.2 E-key, Dual B/M-key 2280 w/SIM；DC-in 12V, 0~60°C |
  
  ### 3.5" SBC
  | 型號 | 狀態 | 時間軸 | 關鍵規格 |
  |---|---|---|---|
  | MIO-5376 | Available (Fanless) | Now Available | AMD Ryzen R2000 4C8T/2C4T；LVDS, HDMI2.0, DP1.4 4K；3 GbE (2 opt. PoE), USB3.2 (int. & ext.)；4 UART, CAN, M.2 E/B/M-key, TPM；DC-in 12-24V |
  | MIO-5379 | Available (Fanless) | 2026 | Intel Arrow Lake-P/U up to 14c, NPU；eDP, 2x HDMI 2.0, 1x Type-C DP Alt.；2x LAN, USB4 w/PD 100W, 2x CAN-FD；M.2 E-Key & B-Key & 2x M-Key NVMe；DC-in 12~24V, EdgeBMC |
  | MIO-5152 | Available (Fanless) | Now Available | Intel Elkhart Lake Celeron/Atom；LVDS, HDMI2.0, DisplayPort；2 GbE, 4 USB3.2, 2 USB2.0, 6 UART；M.2 E/B-key, M-Key for SATA storage；DC-in 12V, 0~60°C |
  | MIO-5154 | Available (Fanless) | Now Available | Intel Alder Lake-N up to 8-Core；LVDS, HDMI2.0, DisplayPort；2x GbE, 6x UART, 6x USB (Int. USB3)；3x M.2 E-key, M-key, B-key；DC-in 12V, 0~60°C |
  | MIO-5854 | Available (Fanless) | 2026 | Intel Twin Lake, 8-core, rear CPU；eDP w/USB, HDMI 2.0, up to 4K2K；4x LAN, 4x COM, 5x USB, 2x CANFD；2x M.2 E/B-key, fTPM, EdgeBMC；DC-in 12~24V, 0~60°C |
  | MIO-5156 | Planning (Fanless) | 2027 | Intel Moon Lake (Next Atom)；**HDMI, eDP, DisplayPort**；2x LAN, 6x UART, **USB3.2 w/DP**；3x M.2 E-key, M-key, B-key；DC-in 12V, 0~60°C |
  | MIO-5880 | Planning (Fanless) | 2026 | Intel Nova Lake-H, BGA, rear CPU；**Dual HDMI, eDP, MCIO (PCIe x4)**；2x LAN, **2x USB4.0 w/DP**, CAN-FD；**4x M.2 E/B/M-key**, EdgeBMC；DC-in 12V, 0~60°C |
  
  ### Pico-ITX
  | 型號 | 狀態 | 時間軸 | 關鍵規格 |
  |---|---|---|---|
  | MIO-2364 | Available (Fanless) | Now Available | Intel Alder Lake-N up to 8-Core；HDMI, LVDS；GbE opt. PoE, USB3, UART, TPM；M.2 E-key, B/M-key 3052/3042；DC-in 12V, 0~60°C |
  | MIO-2366 | Planning (Fanless) | 2027 | Intel Moon Lake (Next Atom)；**HDMI, eDP**；2x LAN, opt. PoE, **USB3.2 w/DP**；M.2 E-key 2230, M-key 3052/3042；DC-in 12V, 0~60°C |
  
  ### 備註
  - 粗體字為簡報中以紅色標示之新/強調規格。
  - 時間軸位置依卡片於橫軸（Now Available / 2026 / 2027）之水平位置推估。
  - 全數型號皆標記 Fanless SKU（除 MIO-4370、MIO-4372 外）。
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_08_r230c1 -->
- **slides_and_charts_ESBC_ESBC_slide_09_r265c1** (Row 265, Col 1, 1906x1046): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ESBC/ESBC_slide_09_r265c1.png)
    # ESBC Product Life Cycle List (Updated)
  
  ## 圖例
  - 🔵 Developing（開發中）
  - 🔴 Phase-out（已停產/淘汰）
  - 🟡 Plan Phase-out（規劃停產）
  
  ## 頂部公告
  - **H1 2026 Phase-out**：MIO-2263, MIO-3260, MIO-3360, MIO-5391, MIO-5272, MIO5251, MIO-5850, PCM-9310, PCM-9365, PCM-3365, PCM-9563, EPC-S101
  - **2029 宣布 EOL、2030 LTS**：MIO-2361, MIO-2360, MIO-5393, MIO-5373, MIO-5350, PCM-9366, EPC-C301, EPC-S202, EPC-S201
  
  ## 產品生命週期明細
  
  | 尺寸/類別 | 系列 | 型號 | Platform | CPU | I/O Hub | Product Status | Platform Launch | Est. EOL Announce | Est. LTB Due | Est. LTS Due | Remark |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | PICO-ITX 2.5" | Coastline | MIO-2375 | Intel Tiger Lake-U | i7/i5/i3-11xxxxE/Celeron 6305E | - | MP | Q3, 2020 | Q1, 2029 | Q1, 2030 | Q3, 2030 | 10y + 5y SPS |
  | PICO-ITX 2.5" | Coastline | MIO-2364 | Intel Alder Lake-N | i3-N305/N97/x7211E | - | MP | Q1, 2023 | Q3, 2031 | Q3, 2032 | Q1, 2033 | 10y + 5y SPS |
  | PICO-ITX 2.5" | Coastline | MIO-2363 | Intel Elkhart Lake | x6425/x6213E/x6211E | - | MP | Q1, 2021 | Q3, 2029 | Q3, 2030 | Q1, 2031 | 10y + 5y SPS |
  | PICO-ITX 2.5" | Coastline | MIO-2361 | Intel Apollo Lake F1 | E39xx/N4200/N3350 | - | 🟡 MP | Q3, 2016 | Q2, 2029 | Q2, 2030 | Q4, 2030 | Update EOL plan due to EU CRA |
  | PICO-ITX 2.5" | Coastline | MIO-2360 | Intel Apollo Lake F1 | E39xx/N4200/N3350 | - | 🟡 MP | Q3, 2016 | Q2, 2029 | Q2, 2030 | Q4, 2030 | Update EOL plan due to EU CRA |
  | PICO-ITX 2.5" | Connector/Cable | MIO-2263 A2 | Intel Bay Trail D1 | E38xx/J1900/N2930 | - | 🔴 Phase out | Q4, 2013 | Q2, 2026 | Q4, 2026 | Q4, 2027 | EOL due to Intel CPU EOL |
  | PICO-ITX 2.5" | Connector/Cable | MIO-3360 | Intel Apollo Lake F1 | E39xx/N4200/N3350 | - | 🔴 Phase out | Q3, 2016 | Q1, 2026 | Q3, 2026 | Q3, 2027 | EOL due to Super I/O EOL |
  | PICO-ITX 2.5" | Connector/Cable | MIO-3260 A2 | Intel Bay Trail D1 | E38xx/J1900/N2930 | - | 🔴 Phase out | Q4, 2013 | Q2, 2026 | Q4, 2026 | Q4, 2027 | EOL due to Intel CPU EOL |
  | 3.5" | MIO | MIO-5393 A2 | Intel Coffee Lake-H Refresh | Xeon E-22xx/i7/i5/i3-9xxx | QM370/CM246 | MP | Q3, 2019 | Q2, 2029 | Q2, 2030 | Q4, 2030 | Update EOL plan due to EU CRA |
  | 3.5" | MIO | MIO-5391 A2 | Intel Kabylake-H | Xeon E3-15xx/i7/i5/i3-7xxx | QM175/CM238 | 🔴 Phase out | Q1, 2017 | Q1, 2026 | Q3, 2026 | Q3, 2027 | EOL due to Intel CPU EOL |
  | 3.5" | MIO | MIO-5381 | Intel Panther Lake | 358H/356H/355/325 | - | Target MP in Q4' 26 | Q1, 2026 | Q3, 2033 | Q3, 2034 | Q1, 2035 | 10y + 5y SPS |
  | 3.5" | MIO | MIO-5380 | AMD Ryzen P100 | P185/P174/P164/P132/P121 | - | Target MP in Q3' 26 | Q3, 2026 | Q1, 2035 | Q1, 2036 | Q3, 2036 | 10y |
  | 3.5" | MIO | MIO-5379 | Intel Arrow Lake-U/H | 255H | - | MP | Q1, 2025 | Q3, 2028 | Q3, 2029 | Q1, 2030 | 5y + 5y SPS |
  | 3.5" | MIO | MIO-5379 | Intel Meteor Lake-U/H | 155H/155U/125U | - | MP | Q4, 2023 | Q2, 2032 | Q2, 2033 | Q4, 2033 | 10y + 5y SPS |
  | 3.5" | MIO | MIO-5377R | Intel Raptor Lake-P/U | i7-1370PE,i7/i5/i3-13xxUE | - | MP | Q1, 2023 | Q3, 2031 | Q3, 2032 | Q1, 2033 | 10y + 5y SPS |
  | 3.5" | MIO | MIO-5377 | Intel Alder Lake-P/U | i7-1270PE,i7/i5/i3-12xxUE | - | MP | Q1, 2022 | Q3, 2030 | Q3, 2031 | Q1, 2032 | 10y + 5y SPS |
  | 3.5" | MIO | MIO-5376 | AMD Ryzen R2000 | R2514/R2314
  <!-- VLM_DETAIL:slides_and_charts_ESBC_ESBC_slide_09_r265c1 -->

### Sheet: LT (1 slides)
- **slides_and_charts_LT_LT_slide_01_r27c1** (Row 27, Col 1, 1079x184): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/LT/LT_slide_01_r27c1.png)
    ## 零組件供貨與成本處理流程
  
  ### 一、New PO / New Project（新訂單／新專案）
  - **決策依據**：PM 根據以下 1) 與 2) 提供 ITP，並需備註 RAM／SSD 成本
  - **來源與交期 (Est. L/T for PCBA ETD)**：
    - 1) 向供應商取得 RAM IC & eMMC 或 SSD → **24+ Weeks**
    - 2) 自灰市 (grey market) 取得關鍵零組件 → **8-9 Weeks**
  
  ### 二、Backlog（既有訂單）
  - **觸發條件**：
    - 1) 客戶要求提前交貨 (pull in)，或
    - 2) 我方無法吸收灰市零組件的成本
  - **處理方式**：PM → 自開放市場 (open market) 取得 NRE-PPV
  
  ### 三、最終處理結果（匯流）
  - **路徑 1**：客戶在 **1-2 days** 內決定採用方案 → 我方自開放市場購買 RAM／關鍵零組件以完成供貨
  - **路徑 2**：客戶指定或 **指派 (assign)** 較便宜的來源 → 我方購買零組件並相應調整價格
  
  > 備註：圖中「assign」以紅色標示，強調客戶主動指定來源的動作。
  <!-- VLM_DETAIL:slides_and_charts_LT_LT_slide_01_r27c1 -->

### Sheet: AIMB (14 slides)
- **slides_and_charts_AIMB_AIMB_slide_01_r6c40** (Row 6, Col 40, 1891x1044): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_01_r6c40.png)
    # Micro-ATX Wide Performance with Multi Platform
  
  ## 產品總表
  
  | 型號 | 插槽數 | CPU 平台 | 記憶體 / 規格 | 網路 / 擴充 | 備註 |
  |---|---|---|---|---|---|
  | **AIMB-588** | 10 | 12th~14th Gen Core i；Core Series 2 (Bartlett Lake) | 24C, DDR5 4400 | PCIe5 x16；2.5GbE x3, USB-C | — |
  | **AIMB-589** | 5 | Core Ultra Series 2 (Arrow Lake-S) | 24C, DDR5 5600 | PCIe5 x16；4 LAN, M.2 x2, USB-C | — |
  | **AIMB-5811** | 10 | Core Series 4 (Nova Lake-S) | 24C, DDR5 | PCIe5 x16 + x8；4 LAN, M.2 x2, USB-C | **Kick off: Aug** |
  | **AIMB-523** | 7 | Ryzen™ Emb. 9000 (2026)；Ryzen™ Emb. 7000 | 24C, DDR5 5600 | PCIe5 x16；6 LAN (2 PSE), AVX-512 | — |
  | **AIMB-523E** | 7 | EPYC™ 4005 series | 24C, DDR5 5600 | Headless；Windows Server | — |
  | **AIMB-593** | 7 | EPYC™ 8004 series | 576G DDR5 | 4 slots PCIe5 x16；Windows Server | — |
  
  ## 平台歸屬
  
  - **Intel Core Ultra**：AIMB-589
  - **Intel Core**：AIMB-588、AIMB-5811
  - **AMD Ryzen Embedded**：AIMB-523
  - **AMD EPYC Embedded**：AIMB-523E、AIMB-593
  
  ## 關鍵日期 / 狀態標註
  
  - **AIMB-5811**：Kick off: Aug（高亮標註）
  - **AIMB-523**：Ryzen™ Emb. 9000 標註年份 **(2026)**
  
  ## 備註
  
  - 型號以高亮/底線標示者：AIMB-5811、AIMB-523E、AIMB-593。
  - 插槽數以卡片左上角圓形數字表示（10 / 5 / 10 / 7 / 7 / 7）。
  - 圖中無價格、百分比趨勢、MP/EOL/Phase-in 日期及組織人名資訊。
  - 品牌：ADVANTECH。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_01_r6c40 -->
- **slides_and_charts_AIMB_AIMB_slide_02_r17c1** (Row 17, Col 1, 1261x713): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_02_r17c1.png)
    # AIMB Portfolio for Target Applications
  
  ## 1. GPU-Accelerated for Edge AI
  - **主軸**：Enable AI Inference with Powerful discrete GPU
  - **支援平台**：NVIDIA、Intel Arc、AMD EPYC
  - **產品型號與規格**：
    - **AIMB-288E**：Type-A MXM GPU
    - **AIMB-292**：Type-B MXM GPU
    - **AIMB-592**：EPYC Four PCIe x16
  - **應用場景**：醫療影像 AI 推論、工廠產線人員監控
  
  ## 2. Intensive Data Processing for Medical
  - **主軸**：Best Combination of CPU perf. & Super Speed I/O
  - **支援平台**：Intel Core i3 / i5 / i7 / i9
  - **產品型號與規格**：
    - **AIMB-279**：12~24V DC Power
    - **AIMB-289**：THIN Mini-ITX, USB-C
    - **AIMB-588**：Best Expansion
  - **應用場景**：手術室影像、醫療手臂設備
  
  ## 3. Camera Connection for Machine Vision
  - **主軸**：Rich I/O to camera devices for visual data capturing
  - **支援平台**：Intel Core i3 / i5 / i7 / i9、AMD Ryzen
  - **產品型號與規格**：
    - **AIMB-208**：1 PCIe, 8 USB
    - **AIMB-508**：2 PCIe & 2 PCI, 4 GbE
    - **AIMB-523**：2 PCIe, 6x 2.5GbE
  - **應用場景**：產線視覺檢測、物流倉儲輸送
  
  ## 4. Mobility for Self Service KIOSK
  - **主軸**：Power saving & Wide temp. higher reliability
  - **支援平台**：Intel Atom、Intel Core Ultra (Meteor Lake)、AMD Ryzen
  - **產品型號與規格**：
    - **AIMB-219**：Amston lake / -20~70C
    - **AIMB-2210**：R8000 + 4x 4K DP
    - **AIMB-233**：-20~70C Wide Temp
  - **應用場景**：城市戶外自助 kiosks、車站月台顯示
  
  ---
  **備註**：圖中未提供 MP/EOL/Phase-in 日期、價格、百分比趨勢、替代型號與組織人名等欄位。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_02_r17c1 -->
- **slides_and_charts_AIMB_AIMB_slide_03_r26c4** (Row 26, Col 4, 1919x1081): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_03_r26c4.png)
    # AIMB Product Overview (Q2 2026)
  
  ## 圖例與標記說明
  - **狀態顏色**：🔴 紅 = MP available｜🔵 藍 = Developing｜⬜ 灰 = Planning
  - **⭐ Star Products**（黃星標記）：AIMB-292、AIMB-279 B1、AIMB-289 A2、AIMB-2210、AIMB-219 B1、AIMB-523、AIMB-588 B1
  - **🤖 AI 標記**：Powerful GPU/NPU inside（AIMB-288E、AIMB-292、AIMB-2710、AIMB-2711、AIMB-2811、AIMB-234、AIMB-2211、AIMB-293、AIMB-589、AIMB-5811）
  - **🟪 Extended Temp.**（粉紅標記）：AIMB-232、AIMB-233、AIMB-218 A2、AIMB-219 A1、AIMB-219 B1
  - **EOL 框線**：涵蓋左側舊型號區（含 AIMB-232、AIMB-215 等被框選）
  - **備註**：Information sharing under NDA
  
  ---
  
  ## Mini-ITX
  
  | 產品線 | 型號 | 規格 / CPU | 狀態 | 備註 |
  |---|---|---|---|---|
  | GPU Acceleration | AIMB-288E | Intel Core 12~14th, Nvidia T1000/A500/A2000/2000Ada | 🔴 | AI |
  | GPU Acceleration | AIMB-292 | Intel Core 12~14th, Nvidia A4500/3500 Ada/A5000 | 🔴 | AI ⭐ |
  | GPU Acceleration | AIMB-294 | NVIDIA AGX Thor T5000 | 🔴 | |
  | Desktop Core Mainstream | AIMB-276 A2 | Intel Core 8th/9th (Coffee lake & R-S) | 🔴 | |
  | Desktop Core Mainstream | AIMB-277 | Intel Core 10th (Comet lake-S/) | 🔴 | |
  | Desktop Core Mainstream | AIMB-278 B1 | Intel Core 12th/13th/14th (Alder & Raptor/R lake-S) | 🔴 | |
  | Desktop Core Mainstream | AIMB-279 A1 | Intel Core 12th/13th/14th | 🔴 | |
  | Desktop Core Mainstream | AIMB-2710 | Intel Core Ultra 2 (Arrow lake-S) | 🔴 | AI |
  | Desktop Core Mainstream | AIMB-279 B1 | Intel Core 12th~14th & Barlett lake 65W | 🔴 | ⭐ |
  | Desktop Core Mainstream | AIMB-2711 | Intel Core (Nova lake-S) | 🔵 | AI |
  | Desktop Core THIN | AIMB-286 | Intel Core 8th/9th (Coffee lake & R-S) | 🔴 | |
  | Desktop Core THIN | AIMB-287 | Intel Core 10th (Comet lake-S/) | 🔴 | |
  | Desktop Core THIN | AIMB-289 A2 | Intel Core 12th~14th & Barlett lake 65W | 🔴 | ⭐ |
  | Desktop Core THIN | AIMB-2811 | Intel Core (Nova lake-S) | ⬜ | AI |
  | Desktop Core Value | AIMB-208 | Intel Core 12th/13th/14th (Alder & Raptor/R lake-S) | 🔴 | |
  | Mobile Intel Core | AIMB-232 | Intel Core 6th/7th (Sky & Kaby lake-U) | 🔴 | 🟪 Ext.Temp |
  | Mobile Intel Core | AIMB-233 | Intel Core 8th (Whiskey lake-U) | 🔴 | 🟪 Ext.Temp |
  | Mobile Intel Core | AIMB-234 | Intel Core Ultra (Panther lake-U/H) | 🔴 | AI |
  | Mobile AMD V-series R-series | AIMB-229 | AMD Ryzen V2000 | 🔴 | |
  | Mobile AMD V-series R-series | AIMB-228 A2 | AMD Ryzen R2000 / Ryzen V1000/R1000 | 🔴 | |
  | Mobile AMD V-series R-series | AIMB-2210 | AMD Ryzen 8000 (Hawk Point) | 🔴 | AI ⭐ |
  | Mobile AMD V-series R-series | AIMB-2211 | AMD P100 | 🔵 | AI |
  | Mobile Qualcomm IQ-X | AIMB-293 | Qualcomm IQ-X SiP / WoA | 🔵 | AI |
  | Mobile Intel Atom | AIMB-215 | Intel Bay Trial | 🔴 | 🟪 Ext.Temp |
  | Mobile Intel Atom | AIMB-217 A3 | Intel Apollo lake | 🔴 | |
  | Mobile Intel Atom | AIMB-218 A2 | Intel Elkhart lake | 🔴 | 🟪 Ext.Temp |
  | Mobile Intel Atom | AIMB-219 A1 | DDR5 design, ADL-N, Amston Lake | 🔴 | 🟪 Ext.Temp |
  | Mobile Intel Atom | AIMB-219 B1 | DDR5 design, ADL-N, Amston Lake / Twin lake | 🔴 | 🟪 Ext.Temp ⭐ |
  | Server Grade Value | AIMB-592 | AMD EPYC 7003 (Milan) | 🔴 | |
  | Server Grade Value | AIMB-593 | AMD EPYC 8004 (Siena) | 🔵 | |
  
  ---
  
  ## Micro-ATX
  
  | 產品線 | 型號 | 規格 / CPU | 狀態 | 備註 |
  |---|---|---|---|---|
  | Desktop AMD | AIMB-522 | AMD Ryzen AM4 5000 | 🔴 | |
  | Desktop AMD | AIMB-523 | AMD Ryzen AM5 7000 | 🔴 | |
  | Desktop AMD | AIMB-523 | AMD Ryzen 9000 | 🔵 | ⭐ |
  | Desktop AMD | AIMB-523E | AMD EPYC 4005 (only Win server) | 🔵 | |
  | Desktop Intel | AIMB-586 | Intel Core 8th/9th (Coffee lake & R-S) | 🔴 | |
  | Desktop Intel | AIMB-587 | Intel Core 10th (Comet lake-S/) | 🔴 | |
  | Desktop Intel | AIMB-588 B1 | Intel Core 12th~14th & Barlett lake 65W | 🔵 | ⭐ |
  | Desktop Intel | AIMB-589 | Intel Core Ultra 2 (Arrow lake-S) | 🔵 | AI |
  | Desktop Intel | AIMB-5811 | Intel Core (Nova lake-S) | ⬜ | AI |
  | Desktop Value | AIMB-506 A2 | Intel Core 8th/9th (Coffee lake & R-S) | 🔴 | |
  | Desktop Value | AIMB-508 | Intel Core 12th/13th/14th (Alder & Raptor/R lake-S) | 🔴 | |
  
  ---
  
  ## Suggested Applications（建議應用對照）
  - **GPU Acceleration / Core Mainstream**：AMR, Robotic, Medical AOI PC, Compact system
  - **Core THIN**：Surgical Robot, Endoscopy, Digital Analyzer
  - **Core Value**：Patient monitor, Dental X ray, AI gate system
  - **Mobile Intel Core**：Factory automation, Smart warehouse,
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_03_r26c4 -->
- **slides_and_charts_AIMB_AIMB_slide_04_r40c40** (Row 40, Col 40, 1810x1031): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_04_r40c40.png)
    # Versatile Mini-ITX with Intel Desktop Core — 產品路線圖
  
  ## 平台總覽
  
  | 平台插槽 | 支援 CPU 世代 | 代號 | MP 狀態 | 型號數 | 生命週期 |
  |---|---|---|---|---|---|
  | LGA 1700 | 12th/13th/14th Gen Core & Core Series 2 | Bartlett Lake | MP | 10 | 2022 ~ 2034 by Generation |
  | LGA 1851 | Core Ultra Series 2 | Arrow Lake-S | MP | 5 | 2025 ~ 2029 |
  | LGA 1954 | Core Ultra 4: Nova Lake-S | — | **Intel EA, launch in 2027** | 10 | 2027 ~ 2036 |
  
  ## LGA 1700（MP，2022~2034 by Generation，共 10 款）
  
  | 型號 | 支援世代 | 定位 | 規格 |
  |---|---|---|---|
  | **AIMB-278** | 12th/13th/14th Gen | Full Function | 24Core, DDR5；PCIe5 x16；ATX 20+8 pin |
  | **AIMB-279 B1** | 12th/13th/14th Gen & Bartlett Lake | Full Function | 24Core, DDR5；PCIe5 x16；12~24V DC |
  | **AIMB-289 A2** | 12th/13th/14th Gen & Bartlett Lake | Low Profile | 24Core, DDR5；Thin I/O stack；12~24V DC |
  
  ## LGA 1851（MP，2025~2029，共 5 款）
  
  | 型號 | 支援世代 | 定位 | 規格 |
  |---|---|---|---|
  | **AIMB-2710** | Core Ultra Series 2 | Full Function | 24Core, DDR5；PCIe5 x16, USB-C；12~24V DC |
  
  ## LGA 1954（Intel EA, launch in 2027，2027~2036，共 10 款）
  
  | 型號 | 支援世代 | 定位 | 規格 | 備註 |
  |---|---|---|---|---|
  | **AIMB-2711** | Core Ultra Series 4 | Full Function | 28Core, DDR5；PCIe5 x16, USB-C；12~24V DC +5VSB | ES available: Q4 |
  | **AIMB-2811** | Core Ultra Series 4 | Low Profile | 24Core, DDR5；Thin I/O stack, USB-C；12~24V DC +5VSB | Kick off: Q4 |
  
  ## 備註
  - 品牌：ADVANTECH；CPU 品牌標識：Intel Core Ultra / Intel Core。
  - LGA 1954（Nova Lake-S）為 Intel EA 階段，預計 2027 上市。
  - 圖中無價格/百分比趨勢數據。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_04_r40c40 -->
- **slides_and_charts_AIMB_AIMB_slide_05_r64c4** (Row 64, Col 4, 1763x947): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_05_r64c4.png)
    # 2026 AIMB New NPI Update
  
  **板型歸屬**：Mini-ITX = [AIMB-2]；Micro-ATX = [AIMB-5]
  
  ## 產品線 1：Up to 64 Cores / Extreme Bandwidth
  規格：576GB DDR, 4x PCIe 16, 10GbE
  
  | 型號 | 平台 | MP | Life |
  |---|---|---|---|
  | AIMB-593 | AMD EPYC 8004 | 2026 Aug | 7Y |
  | AIMB-523 | AMD EPYC 4005 / AMD Ryzen 9000 | 2026 Apr | 3~7Y |
  
  ## 產品線 2：4~28 Cores / Flexible CPU/GPU/NPU
  規格：configurable via PCIe/M.2/MXM
  
  | 型號 | 平台 | MP / 狀態 | Life | 備註 |
  |---|---|---|---|---|
  | AIMB-589 | Intel Arrow Lake-S | MP: 2026 Aug | 5Y | → 演進至 AIMB-588 B1 |
  | AIMB-588 B1 | Intel Bartlett Lake (Hybrid & 125W P-Core) | MP: 2026 March | 10Y | → 演進至 AIMB-5811 |
  | AIMB-5811 | Intel Nova Lake-S | Kick off: Q3 2026 | 10Y | **New** |
  | AIMB-289 A2 | Intel Bartlett Lake (Hybrid SKU 65W) | MP: 2026 Feb | 10Y | → 演進至 AIMB-279 B1 |
  | AIMB-279 B1 | Intel Bartlett Lake (Hybrid SKU 65W) | MP: 2026 Jan | 10Y | → 演進至 AIMB-2711 |
  | AIMB-2711 | Intel Nova Lake-S | EVT stage | 10Y | |
  | AIMB-2811 | Intel Nova Lake-S | Kick off: Q4 2026 | 10Y | |
  
  ## 產品線 3：2~16 Cores / AI Engine Integration
  規格：Compact, Mobile SoC, ET
  
  | 型號 | 平台 | MP / 狀態 | Life | 備註 |
  |---|---|---|---|---|
  | AIMB-293 | Qualcomm X-Elite | MP: 2026 Aug | ~2032 | |
  | AIMB-294 | NVIDIA AGX Thor | MP: 2026 May | ~2032 | |
  | AIMB-2211 | AMD V4000/P100 | EVT stage | 10Y | → 演進至 AIMB-234 |
  | AIMB-234 | Intel Panther Lake | MP: 2026 Aug (CT) | 10Y | |
  
  ## 產品線 4：2~8 Cores / Intel Atom
  規格：Low Power, Fanless, ET
  
  | 型號 | 平台 | MP / 狀態 | Life |
  |---|---|---|---|
  | AIMB-219 B1 | Intel Twin Lake / DDR5 | MP: 2026 Apr | 10Y |
  | AIMB-2110 | Intel Wildcat Lake | Kick off: Q3 2026 | 10Y |
  
  ## 演進/替代關係摘要
  - AIMB-589 → AIMB-588 B1 → AIMB-5811
  - AIMB-289 A2 → AIMB-279 B1 → AIMB-2711
  - AIMB-2211 → AIMB-234
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_05_r64c4 -->
- **slides_and_charts_AIMB_AIMB_slide_06_r150c1** (Row 150, Col 1, 1606x929): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_06_r150c1.png)
    ## Diversify Platform & Native AI on Mini-ITX
  
  **三大訴求：** Easy Upgrade / Easy Integration / Easy Management
  
  | 型號 | AI 算力 | 階段 | 平台 | 關鍵規格 |
  |---|---|---|---|---|
  | **AIMB-234** | SoC 180TOPS | DVT | Intel Panther Lake, 12Xe GPU (Intel Core Ultra) | PCIe5 x8、USB-C alt mode；7 ports USB、3 ports 2.5GbE、CAN2.0；Wide Temp. & Fanless |
  | **AIMB-294** | Thor 2070TOPS | MP | NVIDIA Thor T5000 (NVIDIA Elite Partner) | GMSL camera、4 x 10G optical；QFCS low profile cooler for 130W；Ubuntu 24.04 + Jetpack 7.1 |
  | **AIMB-2211** | NPU 50TOPS | EVT | AMD Ryzen P100 (AMD Ryzen Embedded) | PCIe5 x8、USB-C alt mode；4K Displays、4 ports COM；12~24V DC |
  | **AIMB-293** | NPU 45TOPS | DVT | Qualcomm IQ-X (Snapdragon X Elite) | Windows on Arm；SiP with SoC & LPDDR5；MIPI-CSI、rich I/Os |
  
  **階段備註：**
  - MP（量產）：AIMB-294
  - DVT（設計驗證測試）：AIMB-234、AIMB-293
  - EVT（工程驗證測試）：AIMB-2211
  
  **平台生態：** Intel Core Ultra、NVIDIA Elite Partner、AMD Ryzen Embedded、Snapdragon X Elite
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_06_r150c1 -->
- **slides_and_charts_AIMB_AIMB_slide_07_r197c4** (Row 197, Col 4, 1848x909): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_07_r197c4.png)
    # Ultra Slim All-in-One GPU Acceleration Mini-ITX
  - 定位：Flexible, Scalable and for Space Constrained Applications
  
  ## 技術特點
  - **Low Profile Architecture**
    - 節省空間給其他必要系統功能
    - 穩定可靠設計
  - **Ultra-THIN Cooling System (QFCS)**
    - 支援 115W GPU 與 65W CPU 功耗释放（QFCS 熱技術）
    - 簡化系統整合
  
  ## 主機板型號
  | 型號 | CPU 支援 | AI 效能 | MXM GPU 類型 | MXM GPU 最大功耗 | 散熱 |
  |---|---|---|---|---|---|
  | **AIMB-288E** | Intel 12th/13th/14th Core Desktop | Up to 17.7 TFLOPS | Type-A | 60W | QFCS THIN cooler |
  | **AIMB-292** | Intel 12th/13th/14th Core Desktop | Up to 42.6 TFLOPS | Type-B | 115W | QFCS THIN cooler |
  
  - MXM Type-A 對應：AIMB-288E
  - MXM Type-B/B+ 對應：AIMB-292
  
  ## NVIDIA GPU 產品線（MXM 模組）
  | GPU 型號 | AI 效能 | 記憶體規格 | 備註 |
  |---|---|---|---|
  | Quadro T1000 | 2.6 TFLOPS | GDDR6: 128bit | |
  | RTX A500 | 6.5 TFLOPS | GDDR6: 64bit | |
  | RTX A2000 | 8.6 TFLOPS | GDDR6 8GB, 128bit | |
  | RTX 2000A | 12.9 TFLOPS | GDDR6 8GB, 128bit | **New sku** |
  | RTX 2000B | 17.7 TFLOPS | GDDR7 8GB, 128bit | **2026 NPI** |
  | RTX A4500 | 17.66 TFLOPS | GDDR6: 256bit | |
  | RTX 3500A | 23.04 TFLOPS | GDDR6: 192bit | |
  | RTX 5000A | 42.6 TFLOPS | GDDR6: 256bit | |
  
  > 時間軸備註：圖中無 MP/EOL 日期；僅標記 RTX 2000A 為 New sku、RTX 2000B 為 2026 NPI。無價格/百分比趨勢與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_07_r197c4 -->
- **slides_and_charts_AIMB_AIMB_slide_08_r214c1** (Row 214, Col 1, 1841x946): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_08_r214c1.png)
    # Intel Atom & Entry Level Alternative 產品替代對照
  
  ## 總體原則
  - **EOL 替代**：Intel Atom → Atom 下一代
  - **CPU 分配替代**：Intel Core 3 可考慮 AMD R2000 或 Intel Wildcat Lake (Core series 3)
  - **Note**：產品推薦基於 Price-performance 與 TDP 設計考量
  
  ## 產品線規格
  | 產品線 | 核心/執行緒 | TDP |
  |---|---|---|
  | Atom | 2~4C | 6~12W |
  | Core 3 | 8C | 15~28W |
  
  ## 主機板型號對照表
  
  | 型號 | 記憶體 | CPU 平台 | 規格 | 日期/標籤 |
  |---|---|---|---|---|
  | **AIMB-215** | — | Intel Bay Trail | — | 2026 Phase Out [PCN-A260601] |
  | **AIMB-217 A3** | — | Intel Apollo Lake | Intel SoC Life cycle change to 10Y | — |
  | **AIMB-218 A2** | DDR4 | Intel Elkhart Lake | 2~4C 6.5~10W; 4~32G DDR4; PCIe x1, 6 COM, 8 USB; 12V DC-in | 2031 |
  | **AIMB-219 A1** | DDR4 | Intel ADL-N, Amston Lake | 2~4C 6~12W; 8C 15W (Core i3); 4~32GB DDR4; 7 USB-A + 1 USB-C; 12V DC-in | 2033 / 2035 |
  | **AIMB-219 B1** | DDR5 | Intel ADL-N, AML(ET), Twin Lake | 2~4C 6~12W; 8C 15W (Core i3); 8~32GB DDR5; 7 USB-A + 1 USB-C; 12V DC-in | — |
  | **AIMB-228R A2** | DDR4 | R2312: 2C 25W; R2314: 4C 35W, R2514: 4C 35W | 4~32GB DDR4; PCIe3 x8, 6 COM, 6 USB; DC in 12~24V | 2032；*TDP could be reduced by BIOS custom |
  | **AIMB-2110** | DDR5 | Intel Wildcat lake-U & Refresh | 6~8C 28W; 8~32GB DDR5; I/O will refer AIMB-219; 12V DC-in | 2036；Kick off: Sep；2027/Q3 |
  
  ## AIMB-228R A2 替代對應（AMD R2000 系列）
  - R2312、R2314、R2514
  
  ## AIMB-2110 後續平台演進
  | 平台 | TDP / NPU | 時程 |
  |---|---|---|
  | Wildcat Lake | 15~28W, NPU5 | Kick off, Q3 2026 |
  | + WLC-Refresh | 15~35W, NPU5 | MP, 2027/Q3 |
  | + Moon Lake | 6~15W, NPU5 | MP, 2028/Q2 |
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_08_r214c1 -->
- **slides_and_charts_AIMB_AIMB_slide_09_r246c1** (Row 246, Col 1, 1686x984): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_09_r246c1.png)
    # AIMB-2711 Nova lake-S, Next Gen Mainstream
  副標：Rich I/O Expansion & Latest Technology for Seamless Integration
  
  ## 產品時程 (Intel EAP leading project, align Intel silicon schedule)
  | 階段 | 時間 |
  |---|---|
  | EVT design | Q2 |
  | DVT sample | Dec 2026 |
  | PVT order | Mar 2027 |
  | MP shipment | May 2027 |
  
  ## 電源設計 (Flexible power design)
  - Power design improved
  - Wide Range Power input: **12~24V DC in**
  - Connector Type: (1) 4-pin Phoenix in rear, (2) 8-pin ATX internal, (3) 3-pin header for 5VSB
  - Selected by SKU, **BOM option** with the same hardware design
  
  ## 10Y Longevity / Rich I/O & Expansion (新功能解決項目)
  - PCIe Gen5 x16 (32GT/s)
  - 8 x USB Ports (USB3.2 & USB2)
  - 1 x USB4 expansion thru USB Type-C in Real I/O (comply TBT5)
    - Super speed 40Gbps data transfer
    - DisplayPort (DP alt mode), PCIe3 x4
  - 2 x 2.5GbE, 2 x M.2 M-key (NVMe) & E-key (Wifi/BT)
  
  ## 產品比較表
  | 項目 | AIMB-2710 | AIMB-279 B1 | AIMB-279 A1 | AIMB-275 |
  |---|---|---|---|---|
  | **CPU Package** | LGA1851 (1.6X bigger) | LGA 1700 (1.5X bigger) | LGA 1700 (1.5X bigger) | LGA 1151 |
  | **Essential I/O (LAN)** | 2 x 2.5 GbE | GbE + 2.5 GbE | GbE + 2.5 GbE | 2 x GbE |
  | **Essential I/O (USB)** | 8 x USB Type-A, 1 x USB4 Type-C | 6 x USB Type-A | 6 x USB Type-A | 10 USB Type-A |
  | **Power design (input)** | 12-24V DC in | 12-24V DC in | 12-24V DC in | 12-24V DC in |
  | **Power design (connector)** | Phoenix / ATX 8-pin + 3pin 5VSB | ATX 8-pin + 3pin 5VSB | Phoenix | Phoenix / ATX 4-pin + 3pin 5VSB |
  
  > 註：圖中未出現組織人名與價格/百分比趨勢數據。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_09_r246c1 -->
- **slides_and_charts_AIMB_AIMB_slide_10_r282c1** (Row 282, Col 1, 1746x986): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_10_r282c1.png)
    # AMD Ryzen P100 Series: AIMB-2211
  
  ## 產品時程 (Timeline)
  | 階段 | 時間 |
  |---|---|
  | EVT design | — |
  | Early ES | Q4 2026 |
  | PVT order | Jan 2027 |
  | MP shipment | Feb 2027 |
  
  ## 核心規格
  | 項目 | 規格 |
  |---|---|
  | CPU | Zen Core 8C/16T |
  | 記憶體 | DDR5, 128GB, DDR5 5600MT/s |
  | TDP | 15~54W |
  | NPU | 50 TOPS |
  | USB | 7 x USB Gen3.2 (10Gbps) |
  | COM Ports | 4 x COM Ports |
  | 顯示輸出 | 3 x 4K Display Output |
  | USB Type-C | 有 (DP alt mode) |
  | 儲存/擴充 | M.2 M-KEY、M.2 E-KEY |
  | 圖形擴充 | PCIe X8 dGFX |
  | 網路 | 2 x GbE |
  
  ## Features
  **P100 Elevating NPU & GPU Performance**
  1. XDNA2 AMD Ryzen™ AI Processor，AI 效能較前代提升 up to 3X，支援新興 AI 應用
  2. AMD RDNA3.5 Graphics，高幀率、超低延遲遊戲體驗
  
  **Abundant I/O configuration with latest Technology**
  1. PCIe5 x8、4K 顯示器、豐富 USB 埠
  2. USB Type-C alt mode（單線傳輸 DP 訊號與電源）
  3. M.2 Key-M NVMe SSD & M.2 Key-E 無線連接
  4. 6 COM ports（可選 TTL/Cctalk）；I/O plate 預留 2 個 COM 開孔
  
  ## 後方 IO 備註
  - Rear IO bracket 可adapt 2 x COM
  
  ## Applications
  - PIS
  - Self-service KIOSK
  - Medical Diagnosis
  
  ## 品牌
  - Advantech（圖右下角 logo）
  
  > 註：本簡報未含價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_10_r282c1 -->
- **slides_and_charts_AIMB_AIMB_slide_11_r317c1** (Row 317, Col 1, 1891x1059): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_11_r317c1.png)
    # Advantech AIMB-234 (Mini-ITX)
  
  ## 產品定位
  - **型號**：AIMB-234
  - **形式**：Mini-ITX
  - **處理器**：Intel® Core™ Ultra Processors（Ultra 7 / Ultra 9 / Ultra 5）
  - **Codename**：Panther Lake-H
  - **標語**：Cutting Edge Powerful Mini-ITX, Design to Reliable and Stable Applications
  - **品牌**：ADVANTECH
  
  ## 時程節點 (Lifecycle)
  | 階段 | 時間 |
  |---|---|
  | DVT Stage | 進行中 |
  | EVT design | — |
  | DVT ES | July 2026 |
  | PVT order | Aug 2026 |
  | MP | Aug 2026 |
  | Phase in | 2026/Aug (CT)、2026/Dec (ET) |
  | Longevity | 2035 |
  
  ## Features
  
  ### 高效能平台（AI 加速 / 低延遲）
  1. Intel Panther Lake, SoC peak **180TOPs**
  2. **Xe3 GPU**, 2X improvement vs Arrow Lake-H
  3. 支援 **DDR5-7200 SO-DIMM up to 128GB**
  
  ### 進階 I/O（次世代連接）
  1. Thunderbolt Compliance：**40Gbps USB Type-C**（one cable for display & power）
  2. **PCIe x8 Gen 5**
  3. **M.2 B Key** for bundling w/ Hailo-8 AI module
  4. **M.2 E Key** for Wifi Connection
  5. **M.2 M Key** for NVMe Storage
  
  ### OS & SW 整合（裝置控制到 AI 加速）
  1. 相容 **Windows 11 IoT Enterprise LTSC** 與 **Ubuntu 24.04.2**
  2. **Edge AI SDK**：performance evaluation, accelerate design
  
  ### 15W 電源效率 / 強固寬溫
  1. Anti-Vibration, Robust Connectors, 支援 **3.5G** 振動條件
  2. 作業溫度 **-40~85C**
  3. Anti Board Bending
  4. Fanless & Reliable Thermal Design
  
  ## Applications
  - Portable Ultrasound（可攜式超音波）
  - Collaborate Robot（協作機器人）
  - AMR（自主移動機器人）
  
  ## Materials（QR Code 資源）
  - Product Page
  - Press Release
  - Outside News
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_11_r317c1 -->
- **slides_and_charts_AIMB_AIMB_slide_12_r351c1** (Row 351, Col 1, 1868x894): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_12_r351c1.png)
    # AIMB-234 SKU Plan：Ultra AI Performance & Rugged Wide Temp
  
  ## 時程總覽
  
  | SKU | 樣品計畫日期 | 功耗 | 定位 |
  |---|---|---|---|
  | Performance SKU | DVT sample plan：July 2026 | 25W | AI-enabled System for High Productivity & Low Latency |
  | Rugged SKU | Sample plan：Nov. 2026 | 15W | For Mobile Devices with Power Efficiency & Reliability |
  
  ---
  
  ## Performance SKU (25W)
  
  **Excellent Computing**
  - Panther Lake P-Core + E-Core（TDP 15~25W）
  - 128GB DDR5 memory & 2 NVMe SSD (RAID)
  
  **Scalable AI Engine for AI Inferencing**
  - Native AI：SoC Peak 180 TOPS
  - Scalable AI：
    - Discrete GPU on PCIe gen5 x8（Bandwidth：31.5GB/s）
    - Discrete NPU on M.2 M-key
  
  **Advanced I/O：Thunderbolt**
  - 40Gbps USB Type-C（one cable for display & power）
  - 100W Power source with power extension board
  
  **應用場景**
  - Collaborate Robot
  - Portable Ultrasound
  
  ---
  
  ## Rugged SKU (15W)
  
  **Anti-Vibration, Robust Connectors**
  - SoC onboard & Latch Type Connectors (box header)
  - Fanless & Reliable Thermal Design
  
  **12~24V DC Power Input**
  - Wide range voltage simplified system design
  - Better tolerance for unstable system power
  
  **-40~85C Operating Temp.**
  - Industrial Grade CPU and HW design
  
  **Anti Board Bending**
  - Optimized backplate design
  - 2mm PCB thick（vs. conventional 1.6mm）
  
  **應用場景**
  - AMR
  - Outdoor PIS/HMI
  
  ---
  
  > 備註：圖中未提供價格/百分比趨勢、MP/EOL/Phase-in 日期、替代型號與組織人名等資訊。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_12_r351c1 -->
- **slides_and_charts_AIMB_AIMB_slide_13_r381c1** (Row 381, Col 1, 1875x1038): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_13_r381c1.png)
    # AIMB-593 產品重點摘要
  
  ## 產品定位
  - **型號**：AIMB-593
  - **形式**：Micro-ATX
  - **平台**：AMD EPYC™ 8004 series (EPYC Embedded)
  - **訴求**：Better Scalability & Flexible PCIe Combination Toward High-end Medical Equipment（更佳擴充性與彈性 PCIe 組合，朝向高階醫療設備）
  - **目前階段**：DVT Stage
  - **品牌**：Advantech
  
  ## 生命週期與時程
  | 階段 | 日期 |
  |---|---|
  | Phase in | 2026 / 9 |
  | Longevity | 2033 / Q4 |
  | EVT design | — |
  | DVT ES | July 2026 |
  | PVT order | Aug 2026 |
  | MP | Sep 2026 |
  
  ## Features
  ### Ultimate Performance with AMD 64 Core Processor
  1. 採用 AMD EPYC Server grade Processor，最高 64 cores
  2. TDP：125~225W
  3. 最高 576GB DDR5-4800，6 x channel memory
  
  ### Maximize Functionality with High Bandwidth Expansion
  1. 最高 5 x PCIe Gen5x16 slots，預設內建 4 x PCIe Gen5x16 slots
  2. 2 x MICO 8i slots 可配置為 2 PCIe slots (16 lanes) 或透過 daughterboard 作儲存
  3. 2 x M.2 M-Key 2280 slots (PCIe Gen5 x4) 供高速 NVMe SSDs
  
  ## Rich Embedded Software Support
  1. WISE-DeviceOn 支援遠端存取與高效 OTA 操作
  2. Windows：Windows Server 2025、Windows 11 IoT Enterprise LTSC 2024
  3. Linux：Ubuntu 24.04 (64-bit)
  
  ## Dynamic Thermal Design Release 100% Power
  1. QFCS 冷卻系統可解決 TDP 125W Processor，緊湊且一體式易於整合
  2. 提供高 TDP processor 的熱設計指引，加速嵌入式系統設計
  
  ## Applications
  - High Level Ultrasound
  - Surgical Robot
  - Genetic Engineering
  
  ## Materials
  - Product Page（含 QR Code）
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_13_r381c1 -->
- **slides_and_charts_AIMB_AIMB_slide_14_r419c1** (Row 419, Col 1, 1862x991): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/AIMB/AIMB_slide_14_r419c1.png)
    # AIMB-219 B1 產品重點摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | AIMB-219 B1 |
  | 形式 | Mini-ITX（Fanless 無風扇、省電） |
  | 平台 | Intel® Atom-base（Intel ATOM） |
  | 支援 CPU 世代 | Intel® Alder Lake-N / Intel® Amston Lake / Intel® Twin Lake |
  | Phase in | 2026 / 4 |
  | Longevity（生命週期） | 2034 |
  | 定位 | 戶外應用（Outdoor Applications） |
  
  ## 運算效能（8 核 Core i3）
  - 相容 Alder Lake-N、Amston Lake、Twin Lake；**TDP：6W~15W**
  - CPU 效能突破：**Core i3-N305 & N355**（優於 Whiskey Lake Core i5）
  - 版本差異：
    - **A1 版本**：支援 **DDR4**
    - **B1 版本**：支援 **DDR5**（不同 PCB）
    - 所有功能與 I/O 位置相同，易於從 DDR4 轉移至 DDR5
  
  ## I/O 整合
  - **3 螢幕**輸出，最高 **4K**
  - **9 埠 USB**（含 **1 USB Type-C alt mode**）
  - **2 GbE LAN**（最高 **2.5GbE**）
  - **6 COM**（可選 TTL & CCTalk）
  
  ## 嵌入式軟體
  - **Win11 LTSC / Linux Ubuntu 24.04**
  - **SUSI API**
  - **DeviceOn** 遠端管理
  
  ## 寬溫支援
  - **Ta**：特定 SKU 支援 **-20~70C** 寬溫操作（嚴苛環境）
  - 可選 **-40~85C**（依專案 T-PN 配置）
  - 無風扇設計（Fanless design）
  
  ## 右側圖示補充資訊
  - 首款 THIN Mini-ITX 搭載 **Atom® Core™ i3**（AIMB-219）
  - **Atom® x7000 Series**
  - **2.5x CPU、2x GPU 效能**
  - 連接性與無線：**USB Type-C、M.2 B/E Key**
  - 強固操作：寬溫 **-20~70C**
  
  ## 應用場景（Applications）
  - **HMI**（人機介面）
  - **IVD**（體外診斷）
  - **Self-service KIOSK**（自助 kiosks）
  
  ## 其他資源
  - Product Page（QR Code）
  - Press Release（QR Code）
  
  > 備註：本簡報未提供價格/百分比趨勢、EOL 日期、替代型號與組織人名欄位。
  <!-- VLM_DETAIL:slides_and_charts_AIMB_AIMB_slide_14_r419c1 -->

### Sheet: SOM (14 slides)
- **slides_and_charts_SOM_SOM_slide_01_r23c1** (Row 23, Col 1, 1214x695): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_01_r23c1.png)
    # SOM Overall Roadmap 關鍵資訊彙整
  
  **圖例**：🔴 Available｜🔵 Developing｜⚪ Planning｜🟢 MP（量產標記）
  **時間軸**：New Available → 2025 → 2026 → 2027 → 2028
  
  ## Communication
  
  | 分類 | 型號 | 規格 | 狀態 | 備註/MP |
  |---|---|---|---|---|
  | Server / COM-HPC Server / Site C | SOM-E780 | AMD EPYC 7003 Milan | 🔴 Available | |
  | Server / COM-HPC Server / Site C | SOM-E781 | AMD EPYC 8004 Siena | 🔴 Available | |
  | Server / COM-HPC Server / Site C | SOM-E782 | AMD VENICE SP8 | ⚪ Planning | 🟢 Q4'27 |
  | Server / COM-HPC Server / Site C | SOM-E783 | AMD Next Gen. | ⚪ Planning | TBD |
  | Server / COM-HPC Server / Site D | SOM-D580 | Intel D-2700 IceLake-D HCC | 🔴 Available | |
  | Server / COM-HPC Server / Site D | SOM-D581 | AMD Rushmore | ⚪ Planning | Q2'26 |
  | Server / COM-HPC Server / Site D | SOM-D582 | Intel Palm Ridge | ⚪ Planning | TBD |
  | Networking / COMe Type7 / Base | SOM-5993 | Intel D-1700 IceLake-D LCC | 🔴 Available | |
  | Networking / COMe Type7 / Base | SOM-5994 | Intel Grand Ridge | 🔵 Developing | 🟢 Q1'27 |
  | Networking / COMe Type7 / Base | SOM-5950 | AMD Annapurna | ⚪ Planning | Q2'26 |
  | Networking / COMe Type7 / Base | SOM-5962 | Intel C3000 Denverton | 🔴 Available | |
  
  ## Mainstream — Medical / Automation
  
  | 分類 | 型號 | 規格 | 狀態 | 備註/MP |
  |---|---|---|---|---|
  | COM-HPC Client / Site C | SOM-C350R | Intel 13th Gen RaptorLake-S | 🔴 Available | |
  | COM-HPC Client / Site C | SOM-C350B | Intel 13th Gen RaptorLake-S (Core S2) | 🔴 Available | |
  | COM-HPC Client / Site C | SOM-C351 | Intel Razor Lake-S | ⚪ Planning | TBD |
  | COM-HPC Client / Site B | SOM-B350 | AMD X100 | ⚪ Planning | TBD |
  | COM-HPC Client / Site B | SOM-B351 | Intel Razor Lake-AX | ⚪ Planning | TBD |
  | COM-HPC Client / Site A | SOM-A350 | Intel Core Ultra 100 MeteorLake-U/H | 🔴 Available | |
  | COMe Type6 / Base | SOM-5883 | Intel 11th Gen TigerLake-H | 🔴 Available | |
  | COMe Type6 / Base | SOM-5885 | Intel Core Ultra 100 MeteorLake-U/H | 🔴 Available | |
  | COMe Type6 / Base | SOM-5886 | Intel Core Ultra Panther Lake-H | 🔴 Available | |
  | COMe Type6 / Base | SOM-5887 | Intel Nova Lake-H | 🔵 Developing | 🟢 Q3'27 |
  | COMe Type6 / Base | SOM-5887R | Intel Razor Lake | ⚪ Planning | TBD |
  | COMe Type6 / Compact | SOM-6883 | Intel 11th Gen TigerLake-UPS | 🔴 Available | |
  | COMe Type6 / Compact | SOM-6884 A1 | Intel 13th Gen RaptorLake-P | 🔴 Available | |
  | COMe Type6 / Compact | SOM-6873 | AMD Ryzen 8000 Hawk Point | 🔴 Available | |
  | COMe Type6 / Compact | SOM-6874 | AMD Ryzen P100 | 🔵 Developing | 🟢 Q4'26 |
  | COMe Type6 / Compact | SOM-6886 A1 | Intel Core Ultra Panther Lake-H | 🔵 Developing | 🟢 Q4'26 |
  | COMe Type6 / Compact | SOM-6887 / R A1 | Intel Nova Lake / Razor Lake | ⚪ Planning | Q4'27 |
  | COMe Type6 / Compact | SOM-6875 | AMD P200 | ⚪ Planning | TBD |
  | COMe Type6 / Compact | SOM-6884 A2 | Intel 13th Gen RaptorLake-P | 🔴 Available | |
  | COMe Type6 / Compact | SOM-M250 | Intel Core Ultra Panther Lake-H | 🔴 Available | |
  | COMe Type6 / Compact | SOM-6886 B1 | Intel Core Ultra Panther Lake-H | 🔵 Developing | 🟢 Q4'26 |
  | COMe Type6 / Compact | SOM-6887R B1 | Intel Razor Lake | ⚪ Planning | TBD |
  
  ## Mission Critical
  
  | 分類 | 型號 | 規格 | 狀態 | 備註/MP |
  |---|---|---|---|---|
  | COM-HPC / Mini | SOM-M251 | Intel Razor Lake | ⚪ Planning | TBD |
  | COMe Type6 / Compact | SOM-7583 | Intel 11th Gen TigerLake-UPS | 🔴 Available | |
  
  ## Entry
  
  | 分類 | 型號 | 規格 | 狀態 | 備註/MP |
  |---|---|---|---|---|
  | COMe Type6 / Compact | SOM-6832 | Intel x6000E ElkhartLake | 🔴 Available | |
  | COMe Type6 / Compact | SOM-6833/R | Intel x7000E/RE ADL-N/ASL | 🔴 Available | |
  | COMe Type6 / Compact | SOM-6834 | Intel Wildcat Lake-U | ⚪ Planning | 🟢 Q2'27 |
  | COMe Type6 / Compact | SOM-6834R | Intel WCL-U refresh | ⚪ Planning | TBD |
  | COMe Type6 / Compact | SOM-6835 | Intel Moon Lake | ⚪ Planning | TBD |
  | COMe Type10 / Mini | SOM-7532 | Intel x6000E ElkhartLake | 🔴 Available | |
  | COMe Type10 / Mini | SOM-7533/R | Intel x7000E/RE ADL-N/ASL | 🔴 Available | |
  | COMe Type10 / Mini | SOM-7534 | Intel Wildcat Lake-U | 🔵 Developing | 🟢 Q2'27 |
  | COMe Type10 / Mini | SOM-7534R | Intel WCL-U refresh | ⚪ Planning | TBD |
  | COMe Type10 / Mini | SOM-7535 | Intel Moon Lake | ⚪ Planning | TBD |
  | SMARC / SFF | SOM-2532 | Intel x6000E ElkhartLake | 🔴 Available | |
  | SMARC / SFF | SOM-2533/R | Intel x7000E/RE ADL-N/ASL | 🔴 Available | |
  | SMARC / SFF | SOM-2534 | Intel Wildcat Lake-U | 🔵 Developing | 🟢 Q2'27 |
  | SMARC / SFF | SOM-2534R | Intel WCL-U refresh | ⚪
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_01_r23c1 -->
- **slides_and_charts_SOM_SOM_slide_02_r69c1** (Row 69, Col 1, 1181x665): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_02_r69c1.png)
    # SOM-5992 / SOM-5993 遷移計畫 (Migration Plan)
  
  ## 遷移方向
  - **來源型號**：SOM-5992、SOM-5993 → **目標型號**：SOM-5994
  
  ## 升級效益 (Benefit)
  - **2× CPU 效能**：更高核心數與更新製程節點
  - **2× RAM 效能**：DDR4-2933 或 DDR5-5600 升級路徑
  - **更快 I/O**：PCIe Gen4 + 4×10G KR 就绪 (readiness)
  
  ## 關鍵規格對比 (Key Feature)
  
  | 項目 | SOM-5992 (EOL) | SOM-5993 (CPU 短缺/供應問題) | SOM-5994 (升級推薦) |
  |---|---|---|---|
  | **CPU** | 2–8 cores, 1.5GHz–2.0GHz / 25–45W | 4–10 cores, 1.9GHz–2.4GHz / 40–67W | 8–24 cores, 2.2GHz–2.6GHz / 45–86W |
  | **Memory** | DDR4-2400, 4 slots / 128GB | DDR4-2933, 4 slots / 128GB | DDR5-5600, 2 slots / 128GB |
  | **Ethernet** | 1×1G NB-T + 2×10G KR | 1×2.5G NB-T + 4×10G KR | 1×2.5G NB-T + 4×10G KR |
  | **Pinout version / OS** | R3.0 / Windows 10 | R3.0 / Windows 11 | R3.1 / Yocto |
  
  ## CPU SKU 對比 (基於 8-core 配置)
  
  | 項目 | Xeon D-1548 | Xeon D-1732TE | P6942-3 | P6922-3 |
  |---|---|---|---|---|
  | **Core / Frequency** | 8 Cores / 2.0GHz | 8 Cores / 1.9GHz | 16 Cores / 2.2GHz | 8 Cores / 2.2GHz |
  | **TDP** | 45W | 52W | 66W | 50W |
  | **CPU Mark** | 11,133 | 14,443 | **16,955** | **9,047** |
  | **CPU Price (US$)** | **N+455** | **N+554** | **N+66** | **N** |
  
  > 註：價格欄為相對基準價之差值 (N+ 表示加價，N 表示基準價)。P6942-3 與 P6922-3 為 SOM-5994 對應之 CPU 選項，價格顯著低於 Xeon D 系列。
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_02_r69c1 -->
- **slides_and_charts_SOM_SOM_slide_03_r115c1** (Row 115, Col 1, 1221x679): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_03_r115c1.png)
    ## 產品基本資訊
  - **型號**：SOM-5994
  - **狀態**：Developing（開發中）
  - **平台**：Intel ATOM P6000 Grand Ridge
  - **規格標準**：COM Express Basic Type7 R3.1
  - **標語**：Seamless Data Highways w/ Scalable Expansion — Unlock New Horizons for Complex Computing
  
  ## 生命週期日期
  | 項目 | 時間 |
  |---|---|
  | Phase in | 2027/Jul |
  | Longevity | 2032/Q4 |
  | EVT sample | Ready |
  | DVT sample | Feb., 2026 |
  | PVT sample | Jun., 2027 |
  | MP | Jul., 2027 |
  
  ## CPU 與效能
  - Intel Grand Ridge，最高 **24C/86W**（E-core 最高 2.6GHz），7 年 longevity
  - CPU 效能提升最高 **2x**（對比 ICL-D LCC）
  - CPU 價格下探 2x；SOM-5994 價值提升 **4x**（對比 **SOM-5993**）
  
  ## 記憶體與高速連接性
  - **DDR5 128GB 5600MT/s**，SODIMM 雙插槽
  - 32 lanes PCIe 最高 Gen4
  - 4x 10BASE-KR、USB3 & SATA
  - 128GB 5600MT/s 可處理大量資料工作負載
  - 32 PCIe lanes 可擴展供繪圖、加速器、FPGA、NIC 等使用
  
  ## 工業韌體與安全
  - Rugged DIMM 設計抗震動
  - 寬溫 -40~85、寬電壓
  - TPM 2.0
  - 進階運算：Multi-tasking & VM usage
  
  ## 應用場景
  - Outdoor Workstation（戶外工作站）
  - Networking Infrastructure（網路基礎設施）
  
  ## 其他
  - Materials 時程：EVT Ready → DVT (Feb., 2026) → PVT (Jun., 2027) → MP (Jul., 2027)
  - Product Page：見簡報 QR Code
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_03_r115c1 -->
- **slides_and_charts_SOM_SOM_slide_04_r160c1** (Row 160, Col 1, 1204x661): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_04_r160c1.png)
    # SOM-5897 / SOM-5883 Migration Plan
  
  ## 遷移對應關係
  - **舊款 (EOL / 缺料)**：SOM-5997、SOM-5883
  - **新款 (替代)**：SOM-5885、SOM-5886、SOM-5887
  
  ## Benefit
  | 項目 | 內容 |
  |---|---|
  | CPU 效能 | More than 40% CPU Perf.（Almost 4x from SKL → MTL） |
  | GPU | Powerful GPU Over 3x（Best choice to replace external GPU） |
  | I/O | Faster I/O（PCIe Gen4 & USB4） |
  
  ## 關鍵規格比較 (Key Feature)
  | 項目 | SOM-5897 (EOL) | SOM-5883 (PCH Shortage) | SOM-5885 (Better value) | SOM-5886 (Powerful GPU & AI) | SOM-5887 (Full I/O) |
  |---|---|---|---|---|---|
  | CPU | 2–4 cores, 1.9GHz–2.8GHz / 24 EU | 2–8 cores, 1.5GHz–2.6GHz / 32 EU | 12–16 cores, 1.2GHz–1.7GHz / 128 EU | 8–16 cores, 1.9GHz–2.1GHz / 192 EU | 6–16 cores, Frequency TBD |
  | Integrated AI | No NPU | No NPU | NPU 11 TOPs, platform 34 TOPs | NPU 50 TOPs, platform 180 TOPs | NPU 70 TOPs, platform 200+ TOPs |
  | Memory | DDR4-2133 / 32GB | DDR4-3200 / 128GB | DDR5-5600 / 96GB | DDR5-7200 / 128GB | DDR5-8000 / 128GB |
  | High-speed I/O | 24 lanes PCIe Gen3 / no USB4 / 1G LAN | 24 lanes PCIe up to Gen4 / 1x PCIe x16 | 24 lanes PCIe Gen4 / 2xUSB4 / 2.5G LAN | 20 lanes PCIe Gen4 / 2xUSB4 / 2.5G LAN | 24 lanes PCIe Gen4 (No co-lay) / 2xUSB4 / 2.5G LAN |
  
  ## CPU SKU 比較 (Based on Core i5 configuration)
  | 項目 | SOM-5897 | SOM-5883 | SOM-5885 (HOT SELL) | SOM-5886 | SOM-5887 |
  |---|---|---|---|---|---|
  | CPU SKU | Core i5-6440EQ | Core i5-11500HE | Core Ultra5 125H | Core Ultra5 338H | Core Ultra5 12Xe |
  | Core / Freq. | 4 Cores / 2.7GHz | 6 Cores / 2.6GHz | 14 Cores / 2.2GHz | 12C / 1.9GHz | TBD |
  | TDP | 45W | 45W | 45W | 15 - 65W | 15 - 65W |
  | CPU Mark | 6,985 | 18,857 | **26,255** | **27,812** | **33,374 (Est.)** |
  | GPU Mark | 1,011 | 1,903 | **6,562** | **8,470** | **9,741 (Est.)** |
  | CPU Price (US$) | N+72 (w/o PCH) | N+74 (w/o PCH) | N | N+282 (Ex-GPU Free) | TBD |
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_04_r160c1 -->
- **slides_and_charts_SOM_SOM_slide_05_r204c1** (Row 204, Col 1, 1176x653): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_05_r204c1.png)
    # SOM-6897 / SOM-6884 遷移計畫 (Migration Plan)
  
  ## 遷移方向
  - **來源型號**：SOM-6897、SOM-6884
  - **目標型號**：SOM-6886、SOM-6874
  
  ## 核心效益 (Benefit)
  - **CPU 效能**：提升超過 2 倍 (More than 2x CPU Perf.)；從 SKL → PTL 約 8 倍 (Almost 8x)
  - **GPU 效能**：超過 2 倍 (Powerful GPU Over 2x)；PEG x8 支援彈性 GPU 採用
  - **I/O 速度**：更快 (Faster I/O)；PCIe Gen4 & USB4
  
  ## 關鍵規格比較 (Key Feature)
  
  | 項目 | SOM-6897 (EOL) | SOM-6884 (CPU Shortage) | SOM-6886 A1 (Intel, flexible I/O) | SOM-6874 (AMD, good power efficiency) |
  |---|---|---|---|---|
  | **CPU** | 2 cores, 2.0GHz–2.6GHz / 24 EU | 5–14 cores, 1.1GHz–2.7GHz / 96 EU | 8–16 cores, 1.9GHz–2.1GHz / 192 EU | 8–12 cores, 2.0GHz / 16 GPU CU |
  | **Integrated AI** | No NPU | No NPU | Built-in NPU 50 TOPS, platform 180 TOPS | Built-in NPU 50 TOPS, platform 80 TOPS |
  | **Memory** | DDR3L-1600 / 16GB | DDR4-4800 / 64GB | DDR5-7200 / 128GB | DDR5-5600 / 96GB |
  | **High-speed I/O** | 8 lanes PCIe Gen3 / no USB4 / 1G LAN | 24 lanes PCIe up to Gen4 / 2×USB4 | 20 lanes PCIe Gen4 / 1×USB4 / 2.5G LAN | 18 lanes PCIe Gen4 / 2.5G LAN |
  
  ## CPU SKU 比較 (以 Core i5 配置為基準)
  
  | 項目 | SOM-6897 | SOM-6884 | SOM-6886 A1 | SOM-6874 |
  |---|---|---|---|---|
  | **CPU SKU** | Core i5-6300U | Core i5-1345UE | Core Ultra5 336H | AMD Ryzen P164 |
  | **Core / Freq.** | 2 Cores / 2.4GHz | 10 Cores / 1.4GHz | 12C / 1.9GHz | 8C / 2GHz |
  | **TDP** | 15W | 15W | 15 - 65W | 15 - 54W |
  | **CPU Mark** | 4,472 | 12,739 | 27,943 (Est.) | 25,039 (Est.) |
  | **GPU Mark** | 956 | 2,809 | 4,728 (Est.) | 6,387 (Est.) |
  | **CPU Price (US$)** | N-61 | N-28 | N+54 | N |
  
  ## 備註
  - 價格欄以基準值 N 表示相對趨勢：SOM-6897 = N-61、SOM-6884 = N-28、SOM-6886 = N+54、SOM-6874 = N。
  - SOM-6886 A1 與 SOM-6874 之 CPU/GPU Mark 為 Est. (推估值)。
  - 圖中未提供具體 MP/EOL 日期數字，僅以 EOL 標註 SOM-6897、以 CPU Shortage 標註 SOM-6884。
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_05_r204c1 -->
- **slides_and_charts_SOM_SOM_slide_06_r249c1** (Row 249, Col 1, 1218x673): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_06_r249c1.png)
    # SOM-5886 產品重點摘要
  
  ## 基本資訊
  - **產品型號**：SOM-5886
  - **規格標準**：COM Express Basic Type6 R3.1
  - **處理器平台**：Intel Core Ultra Panther Lake-H
  - **狀態**：Available（High Demand, Now in Mass Production—Order Now）
  - **Phase in**：2026/Jul
  - **Longevity**：2036/Q1
  - **AI 算力**：Native Extreme Performance 180 TOPs（Edge AI Transformation）
  
  ## Features
  
  ### CPU 效能
  1. Intel Panther Lake-H，Up to **16C/65W**，10 年 longevity
  2. Memory Up to 128GB dual-channel DDR5 6400MT/s RAM
  3. Up to **1.2x CPU performance improvement**（Compare to ARL-H）
  
  ### GPU & NPU（AI 運算）
  1. GPU up to **192EU, 1.8x performance improvement**（Compare to ARL-H）
  2. NPU 50 TOPs, GPU 120 TOPs, CPU 10 TOPs → **Total AI performance up to 180 TOPs**
  3. Edge AI SDK for faster AI evaluation & development
  
  ### I/O 介面（Flexible And Ultra-fast）
  1. 20x PCIe Gen4 lanes，包括 1x PEG x8, 1x PEG x4 & 8x PCIe x1
  2. 2.5GbE, 4x USB3.2 Gen2, 4x SATA3.0, LPC
  
  ### Design-in Service（Lead TTM & Success）
  1. 1st QFCS cooling can release 100% performance under 65W @ 60℃
  2. Ready to use SW includes Win11, DeviceOn & **WEDA**
  3. Wide temperature support -40~85℃, ensure reliability
  
  ## Applications
  - Medical Image（醫療影像）
  - Machine Vision（機器視覺）
  
  ## Materials 平台對比表（TOPs SoC Total）
  
  | Platform | TOPs (SoC Total) |
  |---|---|
  | **Intel Panther Lake-H (192 EU)** | **180 TOPs** |
  | Intel Arrow Lake-U/H (128 EU) | 92 TOPs |
  | Intel Meteor Lake-U/H (128 EU) | 34 TOPs |
  | AMD Ryzen 8000 | 39 TOPs |
  
  > 備註：另附 Product Page QR Code。
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_06_r249c1 -->
- **slides_and_charts_SOM_SOM_slide_07_r293c1** (Row 293, Col 1, 1217x682): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_07_r293c1.png)
    # SOM-6874 產品重點摘要
  
  ## 基本資訊
  - **產品型號**：SOM-6874
  - **規格**：COM Express Compact Type6 R3.1
  - **平台**：AMD Ryzen Embedded V4000-H Series
  - **狀態**：Developing
  - **標語**：Smartly Powerful, Efficiently AI-Driven / High Value AI Compute in a Compact Form
  - **Phase in**：2026/Dec
  - **Longevity**：2036/Q1
  
  ## Features
  
  ### 效能 (AI-Enhanced Efficiency)
  1. AMD Ryzen V4000-H，**12C/16T，TDP up to 54W**
  2. Memory Up to 96GB dual-channel DDR5 5600MT/s RAM
  3. AMD Radeon RDNA3.5 Graphics & XDNA2 NPU，**supports up to 50 TOPS**
  
  ### 連接與繪圖 (Versatile Connectivity & High-Resolution Graphics)
  1. **18x PCIe lanes up to Gen4**，including 1x PEG x8 and optional 1x PEG x4
  2. 2.5GbE, 4x USB3.2 Gen2, LPC
  3. 4x independent 4K displays
  
  ### 軟體支援 (Seamless SW support with AI enabling)
  1. Windows 11 LTSC, Ubuntu OS Image & License
  2. Supports Edge AI SDK for AI performance benchmark & development
  
  ## 平台效能比較表
  
  | Platform | Model + CPU SKU | Memory | CPU Mark | 3D Graphic Mark | Memory Mark |
  |---|---|---|---|---|---|
  | AMD P100 | SOM-6874R12-U0A1; P18S; 2.0GHz; 12C | 96GB | **37,559** | **8,516** | 3,157 |
  | AMD R8000 | SOM-6873R7H-H8A1; 8845HS; 3.8GHz; 8C | 96GB | 31,602 | 7,213 | 3,203 |
  | Intel Core Ultra Meteor Lake | SOM-5895C7HV-S4A1; Core Ultra 7-165H; 3.8GHz; 16C | 96GB | 31,387 | 5,896 | 2,754 |
  
  ## Applications
  - Medical Image/Machine Vision
  - Music Mixer
  - Gaming
  
  ## Materials / 時程
  - **Product Page**：含 QR Code
  - **DVT sample**：Ready
  - **PVT sample**：Nov., 2026
  - **MP**：Dec., 2026
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_07_r293c1 -->
- **slides_and_charts_SOM_SOM_slide_08_r339c1** (Row 339, Col 1, 1219x676): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_08_r339c1.png)
    # SOM-5887 產品重點摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | SOM-5887 |
  | 規格標準 | COM Express Basic Type6 R3.1 |
  | 處理器平台 | Intel Core Ultra Nova Lake-H（支援 Intel Core Ultra 7 / Ultra 9 / Ultra 5） |
  | 開發狀態 | Developing（COMING SOON） |
  | Phase in | 2027/Jul |
  | Longevity | 2036/Q4 |
  | 標語 | Where AI Power Meets Greater System Possibilities. Full Functionality. No Trade-Offs. |
  
  ## 核心價值主張
  - **External GPU free** = Less Extra Cost + Smaller System Footprint + Lower Thermal Requirements
  
  ## Features
  
  ### Raise the Bar for Edge Compute
  1. Intel Nova Lake-H：最高 **16C/65W，+20% 效能**（對比 Panther Lake-H）
  2. 記憶體最高 **128GB 雙通道 DDR5 8000MT/s RAM，效能提升 1.25x**
  
  ### External GPU free. Full-Scale AI Acceleration
  1. **92EU iGPU，+15% 效能提升**（對比 Panther Lake-H）
  2. NPU 70 TOPs、GPU 120+ TOPs、CPU 10 TOPs；**Total AI 最高 200+ TOPs**
  
  ### Full-System Connectivity for Every Design Need
  1. **24x PCIe Gen4 lanes**，不犧牲其他 I/O
  2. 2x USB4、2.5GbE、4x USB3.2 Gen2、4x SATA3.0、LPC
  
  ### Accelerate Design-In. Simplify Deployment
  1. 第一層 QCFS 散熱可在 65W @ 60°C 下釋放 100% 效能
  2.  sẵn有軟體包含 Win11 & DeviceOn
  3. WEDA 加速 AI 開發與部署
  
  ## Applications
  - Medical Image（醫療影像）
  - Machine Vision（機器視覺）
  - Test Equipment（測試設備）
  
  ## 樣品與量產時程
  | 階段 | 時間 |
  |---|---|
  | EVT sample | Jan., 2026 |
  | DVT sample | May., 2027 |
  | PVT sample | Jun., 2027 |
  | MP | Jul, 2027 |
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_08_r339c1 -->
- **slides_and_charts_SOM_SOM_slide_09_r359c36** (Row 359, Col 36, 1312x742): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_09_r359c36.jpg)
    ## 圖例 / 狀態定義
  
  - **狀態**：`Available`(紅) / `Developing`(藍) / `Planning`(灰)
  - **時間標籤**：`MP Time`(紅底) / `Kick off Time`(灰底)
  - **溫度等級**：藍 `-20~70°C` / 粉 `-20~80°C` / 紅 `-40~85°C`
  - **其他圖示**：風扇(有風扇)、Fanless(無風扇)
  - **時間軸**：New Available → 2025 → 2026
  
  ## COM Express — Compact T6
  
  | 型號 | 狀態 | CPU 平台 | 規格 | 溫度 |
  |---|---|---|---|---|
  | SOM-6832 | Available | Intel Elkhart Lake | 4C/12W、DDR4-3200、IBECC、COM 3.0 Type 6 | -40~85°C |
  | SOM-6833 | Available | Intel Alder Lake-N | 8C/15W、DDR5-4800、eMMC、COM 3.1 Type 6 | — |
  | SOM-6833R | Available | Intel Amston Lake | 8C/12W、DDR5-4800、eMMC、COM 3.1 Type 6 | -40~85°C |
  
  ## COM Express — Mini T10
  
  | 型號 | 狀態 | CPU 平台 | 規格 | 日期 | 溫度 |
  |---|---|---|---|---|---|
  | SOM-7532 | Available | Intel Elkhart Lake | 4C/12W、Onboard LPDDR4/eMMC、COM 2.1 Type 10 | — | -40~85°C |
  | SOM-7533 | Available | Intel Alder Lake-N | 8C/15W、Onboard LPDDR5/eMMC、COM 3.1 Type 10 | — | — |
  | SOM-7533R | Available | Intel Amston Lake | 8C/12W、Onboard LPDDR5/eMMC、COM 3.1 Type 10 | — | -40~85°C |
  | SOM-7533R | Planning | Intel Amston Lake | 8C/12W、Onboard LPDDR5/eMMC、COM 3.1 Type 10 | Mar.,26 | -40~85°C |
  
  ## Qseven & SMARC — SMARC
  
  | 型號 | 狀態 | CPU 平台 | 規格 | 日期 | 溫度 |
  |---|---|---|---|---|---|
  | SOM-2532 | Available | Intel Elkhart Lake | 4C/12W、Dual GbE w/ TSN(1st model)、SMARC 2.1 (SFF) | — | -40~85°C |
  | SOM-2533 | Available | Intel Alder Lake-N | 8C/15W、Dual 2.5 GbE w/ TSN、SMARC 2.1 (SFF) | — | — |
  | SOM-2533R | Available | Intel Amston Lake | 8C/12W、Dual 2.5 GbE w/ TSN、SMARC 2.1 (SFF) | — | -40~85°C |
  | SOM-2533T | Developing | Intel Twin Lake, up to 8 cores | Onboard LPDDR5、Dual 2.5 GbE w/ TSN、SMARC 2.1 (SFF) | Jan.,26 (MP Time) | — |
  | SOM-2533R | Planning | Intel Amston Lake | 8C/12W、Dual 2.5 GbE w/ TSN、SMARC 2.1 (SFF) | Jan.,26 | -40~85°C |
  
  ## Qseven & SMARC — Qseven
  
  | 型號 | 狀態 | CPU 平台 | 規格 | 溫度 |
  |---|---|---|---|---|
  | SOM-3569 | Available | Intel Apollo Lake (F1) | Onboard LPDDR4/eMMC、TPM2.0、QSeven 2.1 | -40~85°C |
  
  ## 備註
  
  - 型號結尾 `R` 對應 Intel **Amston Lake** 平台；無後綴 `3` 系列對應 **Alder Lake-N**；`2` 系列對應 **Elkhart Lake**。
  - `SOM-2533T` 為 **Twin Lake** 平台(最高 8 cores)，狀態 Developing，MP Time 標記 Jan.,26。
  - Planning 狀態型號：SOM-7533R(Mar.,26)、SOM-2533R(Jan.,26)。
  - 廠牌：**Advantech**。
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_09_r359c36 -->
- **slides_and_charts_SOM_SOM_slide_10_r384c1** (Row 384, Col 1, 1220x673): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_10_r384c1.png)
    # SOM-M250 (COM HPC Mini) 產品關鍵資訊
  
  ## 產品定位
  - **產品型號**：SOM-M250
  - **類別**：COM HPC Mini
  - **標語**：Small in Size with Powerful Speed and Rugged Reliability / Consistent Performance Everywhere
  - **狀態**：Available
  - **CPU 平台**：Intel Core Ultra Panther Lake-H（Intel Core Ultra 7 / Ultra 5）
  
  ## 關鍵日期
  | 項目 | 時間 |
  |---|---|
  | Phase in | 2026/Oct |
  | Longevity | 2036/Q1 |
  
  ## Features
  
  ### Next-Gen Processing Power
  1. Panther Lake-H **16C/25W** CPU，**+19%** CPU perf.（than Intel Core Ultra 200）
  2. Xe LPG GPU up to 192EU，**1.4x** GPU perf.（than Intel Core Ultra 200）
  3. Integrated NPU for AI implementation
  
  ### High-Speed & Scalable Connectivity
  1. Up to **16 PCIe lanes and Up to Gen5**
  2. 2* USB4, 4* USB3.2 Gen2, Dual 2.5G LAN
  3. **10G LAN reference design** on SOM-DH2000 (Carrier)
  
  ### Ruggedized Design for Extreme Conditions
  1. Onboard **LPDDR5 up to 64GB** & **Onboard NVMe SSD up to 1TB**
  2. 8.5~20V wider power input；-40~85 wide temp. support
  3. **2* MIPI CSI (D-PHY), 8* GMSL** by SOM-CM10
  
  ## GMSL Camera Support List on SOM-M250
  | Vendor | Model Name | Sensor | Resolution |
  |---|---|---|---|
  | Appropho | [E-09] AP-IMX415-Mini-C-MAXI-YUV-I | IMX415 | 4K (3840x2160) |
  | Appropho | [E-10] AP-IMX335-Mini-C-MAXI-YUV-I | IMX335 | 5M (2560x1920) |
  | Appropho | [E-11] AP-AR0234-Mini-C-MAXI-YUV-I | AR0234 | 2.3M (1920x1200) |
  | Appropho | [E-13] AP-AR0822-Mini-C-MAXI-YUV-I | AR0822 | 4K (3840x2160) |
  
  ## Applications
  - Drone
  - Humanoid Robot
  
  ## 合作夥伴 / 客戶 Logos
  - **晶片/技術**：ANDURIL、Raytheon、L3HARRIS、Systel
  - **工業/航太/防務**：BOEING、CURTISS-WRIGHT、BROADCOM、ADVANTEST、Agility、RAFAEL、Elbit Systems、EMERSON、苏州国浩、CAMCO、LEONARDO、SAAB、BAYKAR、L3DA、ALITER
  
  ## 商業目標
  - **Over 20+ design-in**
  - **Biz Scope up to US$20M**
  
  ## 其他
  - Product Page：附 QR Code（見簡報）
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_10_r384c1 -->
- **slides_and_charts_SOM_SOM_slide_11_r429c1** (Row 429, Col 1, 1220x674): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_11_r429c1.png)
    # SOM-6886 A1/B1 產品關鍵資訊
  
  ## 基本資訊
  - **產品型號**：SOM-6886 A1 / B1
  - **規格標準**：COM Express Compact Type6 R3.1
  - **平台**：Intel Core Ultra Panther Lake-H（支援 Intel Core Ultra 7 / Ultra 5）
  - **狀態**：Developing
  - **定位**：Holistic Platform Excellence for Next-Gen Edge Computing / Adaptive Edge Foundation Driving AI Transformation
  
  ## 生命週期時程
  | 項目 | 型號 | 日期 |
  |---|---|---|
  | Phase in | A1 | 2026/Dec |
  | Phase in | B1 | 2027/Jan |
  | Longevity | — | 2036/Q1 |
  
  ## Features 規格
  
  ### Next-Generation Compute for Intelligent Acceleration
  1. Intel Panther Lake-H，最高 **16C/65W**，COMe Compact **95x95mm**
  2. 192 EU GFX，效能提升 **1.5x**（Compare to ARL-H）
  3. NPU 50 TOPS，Total SoC 180 TOPS，2x AI TOPS（Compare to ARL-H）
  
  ### Adaptive Architecture for Diverse Memory Solutions
  1. **Two types of PCB design to fulfill different RAM usage**
  2. A1 支援 DDR5 最高 **128GB 7200MT/s**
  3. B1 支援 LPDDR5 最高 **64GB 9600 MT/s**
  
  ### High-Bandwidth Connectivity Driving Vision Innovation
  1. 最高 20x PCIe Gen4、3x USB3、2x USB4
  2. **1x MIPI-CSI C-PHY** for machine vision applications
  3. 最高 **8x GMSL with SOM-CM10**
  
  ### Reliable Platform Ensuring Rugged Operational Integrity
  1. Onboard NVMe SSD 最高 1TB by PCIe Gen4 x4
  2. 支援寬溫 **-40~85°C** 與寬電壓
  3. AS9100 compliance
  
  ## Applications
  - Medical Image
  - Machine Vision
  - Mission Critical
  
  ## Materials 時間軸
  | 型號 | DVT sample | PVT sample | MP |
  |---|---|---|---|
  | A1 | Ready | Nov., 2026 | Dec., 2026 |
  | B1 | Ready | Dec., 2026 | Jan., 2027 |
  
  - **Product Page**：含 QR Code（見簡報 Materials 區）
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_11_r429c1 -->
- **slides_and_charts_SOM_SOM_slide_12_r474c1** (Row 474, Col 1, 1217x685): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_12_r474c1.png)
    # Powerful SOM Modules for Automation & Entry Medical
  
  **副標題：** 新一代最高 4 + 4LPE Cores CPU，6-25W TDP，整合 NPU
  
  ## 產品定位與規格重點
  
  - **CPU 效能：** +16% CPU（vs i3-N305）
  - **AI 效能：** 3.7x AI，40 TOPs（vs Raptor Lake-U Series）
  - **平台組合：** Wildcat Lake/Refresh + Moon Lake
  - **記憶體：** LPDDR5x 7467MT/s 32GB；DDR5 6400MT/s 64GB
  - **儲存：** UFS3.1 最高 512GB（3x 速度 vs eMMC，成本相近）
  
  ## 模組型號
  
  | 型號 | 規格形式 |
  |---|---|
  | SOM-2534 | SMARC |
  | SOM-7534 | COMe Mini |
  | SOM-6534 | COMe Compact |
  
  ## CPU Passmark（分數）
  
  | 處理器 | 分數 | 備註 |
  |---|---|---|
  | Wildcat Lake-U Core Ultra 315 (15W) | 10641 | (Est.) 領先 |
  | AlderLake N/Amston Lake i3-N305 (15W) | 9121 | 對照組 |
  | Elkhart Lake - X6425E (12W) | 4266 | |
  | SkyLake-U i3-6100U (15W) | 3208 | |
  
  ## 3D Graphic Mark（分數）
  
  | 處理器 | 分數 | 備註 |
  |---|---|---|
  | Wildcat Lake-U Core Ultra 315 (15W) | 1983 | (Est.) 領先 |
  | AlderLake N/Amston Lake i3-N305 | 1322 | 對照組 |
  | Elkhart Lake X6425E | 993 | |
  | SkyLake-U i3-6100U | 1133 | |
  
  ## 應用場景（圖示）
  
  - 醫療（超音波/筆式醫療裝置）
  - 自動化（工廠機械手臂）
  - 醫療/檢驗設備
  - 智慧城市/物聯網
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_12_r474c1 -->
- **slides_and_charts_SOM_SOM_slide_13_r520c1** (Row 520, Col 1, 1222x682): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_13_r520c1.png)
    # SOM-2534 產品摘要（SMARC v2.2）
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | SOM-2534 |
  | 平台 | Intel Core Ultra Wildcat Lake-U（Ultra 7 / Ultra 5 / Ultra 3） |
  | 開發狀態 | Developing / COMING SOON |
  | Phase in | 2027/Apr |
  | Longevity | 2036/Q1 |
  | 定位 | Performance-Ready SMARC for the Edge（Run more workloads & Expand with ease） |
  
  ## Features — More Compute, More Graphics, Built-In AI
  - **CPU**：Wildcat Lake-U **6C/25W**，**+16% CPU perf.**（Compare to ADL-N Core i3）
  - **GPU**：**32EU GFX**，**1.5x GPU perf.**（Compare to ADL-N Core i3）
  - **NPU**：Integrated NPU for AI implementation，**platform AI up to 40 TOPs**
  
  ## Features — Built for Faster, More Connected Edge Systems
  - **記憶體**：Onboard LPDDR5x up to **32GB 7466MT/s**
  - **儲存**：Onboard UFS up to **512GB（+3x speed vs eMMC5.1）**
  - **介面**：**4x PCIe Gen4**，Dual 2.5GbE，USB3
  
  ## Secure by Design & Ready to Deploy
  1. Discrete TPM2.0 onboard
  2. WEDA achieve the most fast AI development & deployment
  3. Windows11, Ubuntu & DeviceOn ready to use SW
  
  ## 樣品/量產時程
  | 階段 | 日期 |
  |---|---|
  | EVT sample | Nov., 2026 |
  | DVT sample | Jan., 2027 |
  | PVT sample | Mar., 2027 |
  | MP | Apr., 2027 |
  
  > 註：1st batch sample is going to be ready. Pls Booking sample ASAP
  
  ## Applications
  - Medical IoT & Portable Device
  - Factory/Machine Automation
  - Edge IoT/Gateway Networking controller
  
  ## Materials
  - Product Page：COMING SOON（QR Code）
  
  ## 品牌
  - ADVANTECH
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_13_r520c1 -->
- **slides_and_charts_SOM_SOM_slide_14_r565c1** (Row 565, Col 1, 1219x684): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SOM/SOM_slide_14_r565c1.png)
    # Entry New Models Development Plan
  
  **策略建議：** 自 Q3'27 起建議轉向 Wildcat Lake & Moon Lake
  
  ## 時間軸基準
  - 年度：2027（Jan ~ Dec）
  
  ## Existing Entry Models（供給問題與替代節點）
  
  | 產品線分類 | 事件 | 替代/替換節點 | 供給持續至 |
  |---|---|---|---|
  | Bay Trail | EOL | — | — |
  | APL | Intel Supply Issue | — | Till Q1'31 |
  | EHL | Intel Supply Issue（Next batch est. Q4'27） | NPG-171 replacement ready（約 Aug） | Till Q1'31 |
  | ADL/ASL | Intel Supply Issue | NPG-171 & 8B LPDDR replacement ready（約 Mar） | Till Q1'33 |
  
  ## Intel WCL & MNL（新機開發里程碑）
  
  | 型號 | 里程碑事件 | 持續至 |
  |---|---|---|
  | SOM-2534 | Mar：SOM-2534 MP(WCL/R)；Aug、Nov 標記節點 | Till Q1'36 |
  | SOM-7534 | Jun：SOM-7534 MP(WCL/R)；Aug、Nov 標記節點 | Till Q1'36 |
  | SOM-6834 | Aug：Moon Lake Sample Ready (4C/6W-15W TDP)；Oct：SOM-6834 MP(WCL/R)；Nov：Moon Lake Model MP (4C/6W-15W TDP) | Till Q1'36 |
  
  ## 關鍵替代型號
  - **NPG-171**：替換節點（EHL 約 Aug 就緒；ADL/ASL 與 8B LPDDR 約 Mar 就緒）
  - **8B LPDDR**：與 NPG-171 共同作為 ADL/ASL 替代方案
  
  ## 關鍵規格
  - Moon Lake（SOM-6834）：4C/6W-15W TDP
  
  ## 備註
  - 圖中未含組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_SOM_SOM_slide_14_r565c1 -->

### Sheet: EBC,DS (17 slides)
- **slides_and_charts_EBC_DS_EBC_DS_slide_01_r24c17** (Row 24, Col 17, 1740x974): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_01_r24c17.jpg)
    ## DS Series Product Roadmap（Advantech）
  
  ### 圖例（Legend）
  - **狀態**：🟥 Available｜🟦 Developing｜⬜ PGbEning
  - **時間標記**：🟥 MP Time｜⬜ Kick-off Time
  - **溫度/特性**：🟦 STD Temp｜🟪 Semi-Wide Temp｜🟥 Wide Temp｜⊗ Fanless｜⌘ AI+
  - **時間軸**：左側 = New Available；右側 = 2026 起（MP 日期）
  
  ---
  
  ### Compact
  | 型號 | 狀態 | CPU | I/O / 規格 | 尺寸 / 電壓 | 日期 | 標記 |
  |---|---|---|---|---|---|---|
  | DS-410 | Available | Intel 11th Celeron J series | HDMI, VGA, 2xGbE, 2xUSB3, RJ11 | 124x116x26 mm, 19VDC | — | ⊗, 🟦 |
  | DS-450 | Available | Intel 11th Celeron J series | 2x HDMI, 2xGbE, 2xUSB3 | 160x115x44 mm, 19 VDC | — | 🟦 |
  | DS-430 | PGbEning | Intel 14th Twin Lake N355 | 2xHDMI, 2xDP, 2xGbE | — | April'26 | ⊗, 🟦 |
  
  ### DooH / Adaptive
  | 型號 | 狀態 | CPU | I/O / 規格 | 尺寸 / 電壓 | 日期 | 標記 |
  |---|---|---|---|---|---|---|
  | DS-330 | Available | Intel 12th Atom x7000 | 2xHDMI, 2xGbE, 4xUSB3, USBC | 180x150x35, 12~24 VDC | Sep'25 | ⌘, ⊗ |
  | DS-540 | Developing | Intel Twin Lake | 1xHDMI, 1xVGA, 2xGbE, 2xUSB | 180x150x35mm, 12-24VDC | Oct'25 | ⌘, ⊗, 🟦 |
  | DS-380 | Developing | Intel Core Ultra5 | 4xHDMI, 2xGbE, 2x USB3 | 180x177x38mm, 19 VDC | Feb'26 | ⌘, ⊗, 🟥 |
  | DS-354 | PGbEning | AMD Ryzen 8000 | 4xHDMI, 2xGbE, 4xUSB3 | 180x150x35, 12~24 VDC | Jun'26 | ⌘, ⊗, 🟥 |
  | DS-381 (OOB) | PGbEning | Intel Panther Lake | 1xHDMI, 2xGbE, 4xUSB | 180x177x38mm, 19 VDC | Jul'26 | ⌘, ⊗, 🟥 |
  | DS-382 | PGbEning | Intel Wildcat Lake | 4xHDMI, 2xGbE, 4xUSB | 180x150x35, 12~24 VDC | May'26 | ⌘, ⊗, 🟥 |
  | DS-351 (OOB) | PGbEning | AMD Ryzen R2000 | 4xHDMI, 2xGbE, 4xUSB3 | 180x150x35, 12~24 VDC | Feb'26 | ⊗, 🟥 |
  | DS-352 | PGbEning | AMD Ryzen Medocino | 4xHDMI, 2xGbE, 4xUSB | 180x177x38mm, 19 VDC | Sep'26 | ⊗, 🟥 |
  
  ### SDM
  | 型號 | 狀態 | CPU | I/O / 規格 | 尺寸 / 電壓 | 日期 | 標記 |
  |---|---|---|---|---|---|---|
  | DS-202 (SDM-L) | Available | Intel 11th Atom x6000 | mDP, Finger: HDMI, DP, GbE, 2xUSB3 | 175x100x20 mm, 12 VDC | — | ⊗ |
  | DS-230 (SDM-L) | Available | Intel 12th 13th Core-i / Pentium | DP, Finger: HDMI, DP, GbE, 2xUSB3 | 175x100x20 mm, 12VDC | — | ⊗, 🟦 |
  | DS-281 (SDM-L) | Developing | Intel Panther Lake | DP, Finger: HDMI, DP, GbE, 2xUSB | 175x100x20 mm, 12VDC | Oct'26 | ⌘, 🟥 |
  | DS-231 (SDM-L) | PGbEning | Intel Twin Lake | HDMI, Finger: HDMI, DP, GbE, 2xUSB3 | 175x100x20 mm, 12VDC | Apr'26 | ⌘, 🟦 |
  | DS-282 (SDM-L) | PGbEning | Intel Wildcat Lake | HDMI, Finger: HDMI, DP, GbE, 2xUSB3 | 175x100x20 mm, 12VDC | Jun'26 | ⌘, 🟦 |
  
  ### Ultra Slim
  | 型號 | 狀態 | CPU | I/O / 規格 | 尺寸 / 電壓 | 日期 | 標記 |
  |---|---|---|---|---|---|---|
  | DS-082 | Available | AMD Ryzen R1000/V1000 | 4xHDMI, GbE, 2xUSB3 | 180x190x19 mm, 19VDC | — | 🟦 |
  | DS-084 (OOB) | Available | AMD Ryzen R2000 | 4x HDMI, 2x GbE, 2xUSB3 | 180x190x19 mm, 19VDC | — | 🟦 |
  | DS-054 | Developing | AMD Ryzen 8000 | 4xHDMI, 2xGbE, 4xUSB3 | 180x177x29, 12~24VDC | Jul'26 | ⌘, 🟦 |
  | DS-052 | PGbEning | AMD Ryzen Mendocino | 4xHDMI, 2xGbE, 4xUSB | 180x177
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_01_r24c17 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_02_r25c1** (Row 25, Col 1, 1436x800): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_02_r25c1.png)
    ## ARK Series Product Roadmap（Advantech）
  
  ### 圖例
  - **狀態**：🔴 Available｜🔵 Developing｜⚪ Planning
  - **日期**：🔴 MP Time｜⚪ Kick-off Time
  - **溫度圖示**：🟦 -20~60°C｜🟪 -20~70°C｜🟥 -40/30~60/70°C
  - **標記**：Fanless（無風扇圖示）｜AI+（AI 圖示）
  
  ### Performance
  | 型號 | 狀態 | 關鍵規格 | 溫度 | 標記 | 日期 |
  |---|---|---|---|---|---|
  | ARK-3533 | 🔴 Available | Intel 12/13/14th gen 35W Core i；4×LAN, 8×COM, 8×USB；9-36VDC in；200×215×75mm | -20~60°C | Fanless | — |
  | ARK-3534 | 🔴 Available | Intel 14th gen 65W DT Core i；PCI/PCIe x4/PCIe x16 slot；ECC memory & SW RAID on D SKU；9-36VDC in；156×204×230mm | -20~60°C | Fanless | — |
  | ARK-3535 | 🔴 Available | AMD RYZEN 8845HS/8640U, BGA；NPU/CPU/GPU with 39TOPS for AI；9-36VDC in；200×215×75mm | -20~60°C | AI+ | — |
  | ARK-3537 | ⚪ Planning | Intel Nova Lake-S, LGA；4×LAN, 2×PoE/PoE+ support；9-36VDC in；200×215×75mm (65W full) | -20~50°C | Fanless, AI+ | Kick-off **Jul'26** |
  
  ### Flexible
  | 型號 | 狀態 | 關鍵規格 | 溫度 | 標記 | 日期 |
  |---|---|---|---|---|---|
  | ARK-2232L | 🔴 Available | Intel EHL E3940；iDoor + AMIO expansions；12VDC in；260×140.2×44mm | -20~60°C | Fanless | — |
  |
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_02_r25c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_03_r51c18** (Row 51, Col 18, 1738x975): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_03_r51c18.jpg)
    ## DS-011 產品重點摘要（Digital Smart Appliance）
  
  ### 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | DS-011 |
  | 產品定位 | Low Power Consumption, Edge AI Display Box with Qualcomm QCS 6490 & WOA |
  | 平台 | Qualcomm QCS 6490（Dragonwing）, Fanless + Low power, Edge-AI Signage Box |
  | Phase-in | 2025 / 11 |
  | Longevity | 2035 / Q4 |
  | 機身厚度 | 23mm（最薄 Qualcomm-IPC） |
  | 品牌/認證 | ADVANTECH、TAIWAN EXCELLENCE |
  
  ### Features
  - **Best power efficient solution by Qualcomm SoC**
    - Up to 2.7GHz & 12 TOPS DSP/NSP AI engine，支援多 AI 模型
    - Dual HDMI 2.1 TMDS：4K H.265 decode 能力
    - Multi-OS：Linux Ubuntu、Yocto；Android 15；Win11 on Arm（OS 支援 app 開發者）
  - **GMSL/IP Camera & Multi-IO for Rich Peripheral**
    - 2x GMSL input：即時推論、影像、人類行為分析
    - 多重 LAN、USB、Type-C、RS-232 埠，支援零售/安防/數位標牌的多攝影機 AI 部署
  - **Multiple OS, Ready Qualcomm AI-Hub, Edge-AI SDK and VisionSense**
    - 支援 Linux Yocto、WOA、Android 15
    - 180+ Models 於 Qualcomm AI-Hub，全部在 NPU 運行 < 300 MB VRAM
    - Edge-AI SDK 快速 AI 模型 POC；Device-on Orchestration 支援 OTA
    - VisionSense AI 模組：Face Vision、People Vision、Object Vision
  - **23mm, the Slimmest Qualcomm-IPC for Limited space**
    - 8 Watt Fanless 散熱方案，無灰塵/噪音疑慮
    - 易安裝於電視牆後或有限空間
    - 支援 Wall mount 與 Rack mount（IT 機房）
  
  ### Applications
  - Security of Smart City
  - Logistic, object of Safety
  - Un-maned job, Public Space
  
  ### Materials（QR Code）
  - Product Page
  - Press Release
  - Case Study
  
  > 備註：圖中未提供價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_03_r51c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_04_r53c1** (Row 53, Col 1, 1446x811): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_04_r53c1.png)
    # Leading Fan-less Edge Intelligent Systems（無風扇邊緣智慧系統）
  
  ## 產品線總表
  
  | 應用場景 | 型號 | 關鍵規格 / 特色 | 認證 / 生態系 |
  |---|---|---|---|
  | Semiconductor Equipment（半導體設備） | **ARK-1100** | 緊湊型、最多 10 個必要 I/O；低功耗入門運算；RF 整合且已認證 | Advantech **RED-DA** Pre-Certified |
  | Battery Control System（電池控制系統） | **ARK-1200** | DIN 导轨安裝、單側 I/O；最高 ULV Core I 運算；ET SKU 支援 **-40~70°C** | **DIN Rail** |
  | KIOSK（自助 kiosks） | **ARK-2200** | 最高 Low Power Core I；強固型解決方案；I-door I/O 擴充 | **iDoor** |
  | Robotic Automation（機器人自動化） | **ARK-3000** | Desktop+ 效能；PCIe/PCI 擴充；**2~4** 儲存容量 | **Multi Expansion** |
  | AI & Security（AI 與資安） | **More Add-on Value** | 附加價值軟體套件 | Advantech **IEC 62443-4-2** Pre-Certified；**EdgeAI SDK**；**Robotic Suite**；Advantech **WEDA** |
  
  ## 通用平台規格（底部）
  
  - **Fan-less Design**：可靠且靜音運作（Reliable & Silent Operation）
  - **Wide Temperature**：**-20°C ~ up to 60°C**
  - **Global Certification**：**CE / FCC / CB / UL / BSMI / CCC / UKCA**
  
  ## 備註
  - 圖中未提供 MP/EOL/Phase-in 日期、價格或百分比趨勢、替代型號與組織人名欄位。
  - 認證 shields 標註：ARK-1100 為 RED-DA Pre-Certified；AI & Security 欄為 IEC 62443-4-2 Pre-Certified。
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_04_r53c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_05_r78c18** (Row 78, Col 18, 1731x971): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_05_r78c18.jpg)
    ## 產品基本資訊
  
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | **DS-015** |
  | 產品類別 | Digital Smart Appliance |
  | 開發狀態 | In Development |
  | 產品定位 | Powerful Edge AI PC Box with NVIDIA Jetson Orin Nano/NX Super Mode |
  | 品牌 | Advantech |
  | 機身高度 | 29.9 mm |
  | 作業系統 | Ubuntu 22.04 |
  | Phase-in | 2026 / 05 |
  | Longevity | 2032 / 02 |
  
  ## 核心運算平台
  
  - **NVIDIA Jetson Orin Nano 4/8G**，內建 1024 CUDA + 32 Tensor Core
  - 支援 **Jetson Orin NX**，Super Mode 下最高 **157 TOPS** Edge-AI 效能（25 W）
  - 記憶體配置：Orin Nano（4GB / 8GB）、Orin NX（8GB / 16GB）
  
  ## Features
  
  ### Up to 157 TOPS Edge-AI Performance with Jetson Orin NX
  - 搭載 NVIDIA Jetson Orin Nano（4GB / 8GB）與 Orin NX（8GB / 16GB）
  - Super Mode 下提供最高 157 TOPS AI 效能（25 W）
  - 預載 JetPack 6.2，含 CUDA 12.6 / TensorRT 10.3 / cuDNN 9.3，最佳化 Edge-AI 部署
  
  ### Ready AI Software Environment with Cloud Integration
  - 預載 Ubuntu 22.04 + JetPack 6.2 SDK，內建 Advantech Edge-AI Framework
  - 支援快速 AI 模型部署、OTA 韌體更新、DeviceOn 雲端管理
  - VisionSense AI 模組：Face Vision、People Vision、Object Vision
  
  ### GMSL/IP Camera & Multi-IO for Rich Peripheral
  - 優異編解碼效能，支援多串流攝影機
  - 多重 LAN、USB、Type-C、RS-232 埠，支援零售、安防、數位 signage 的多元週邊與多攝影機 AI 部署
  
  ### Ultra-Slim 29.9 mm Smart-Fan Design
  - 全鋁機身，整體高度僅 29.9 mm — 業界最薄 Orin-based 系統
  - Smart Fan 搭配風道設計，防止持續高 AI 運算時熱降頻
  - 多元安裝選項 — 支援壁掛與 VESA 安裝，適合空間受限環境
  
  ## Applications
  
  - Factory Security & Safety
  - Smart City Analysis
  - SLM Self-Service Kiosk
  
  ## Materials / 資源
  
  | 資源 | 狀態 |
  |---|---|
  | Product Page | 提供 QR Code |
  | Press Release | Coming Soon |
  | eBook | 提供 QR Code |
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_05_r78c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_06_r80c1** (Row 80, Col 1, 1418x797): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_06_r80c1.png)
    ## ARK-2252 Edge AI Platform（Advantech）
  
  ### 產品定位與上市
  - **型號**：ARK-2252
  - **產品類型**：Edge AI Platform
  - **預計上市**：July 2026（Est. Launch）
  - **核心標籤**：AI 180 TOPS｜Wide Temp.｜Modular｜Real-Time
  - **製程/平台標示**：Intel 18A
  
  ### 關鍵規格與功能
  | 類別 | 內容 |
  |---|---|
  | 運算效能 | High Performance，180 TOPS |
  | AI 開發部署 | WEDA Support（Edge AI Development & Deployment） |
  | 工業可靠性 | Industrial Reliable，-20~60°C，Fanless |
  | 即時控制 | TCC & TSN Real-Time Control（TSN、TCC、Deterministic Real-Time） |
  | 供電/資料 | PoE Support（Power + Data over Ethernet） |
  | 擴充 | M.2 iDoor Support（Modular I/O Expansion） |
  
  ### 目標應用（Built For）
  - Robotics
  - Machine Vision
  - Factory Automation
  - AGV / AMR
  
  ### 底部規格摘要
  - **工作溫度**：Wide Temp. -20~60°C
  - **運運等級**：Industrial Grade，24/7 Operation
  - **I/O 介面**：Rich I/O — LAN / COM / USB
  
  > 備註：圖中未提供價格、EOL/Phase-in 日期、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_06_r80c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_07_r106c18** (Row 106, Col 18, 1717x979): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_07_r106c18.jpg)
    # Advantech DS-085 產品摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | DS-085 |
  | 產品定位 | Ultra Slim，最薄 4K 數位看板播放器，Rich IO 多元應用 |
  | CPU | Intel Core / Celeron 處理器 |
  | Phase in | MP |
  | Longevity（生命週期） | 2030 |
  | 機身厚度 | 19mm |
  
  ## 核心規格與特色
  - **4 組獨立 4K 輸出（HDMI 2.0）**
    - Intel i3/i5 Core™ / Celeron®：高效能低功耗（15–28 W）
    - Intel Iris® Xe Graphics：支援 4 × 4K @ 60 Hz 播放，AV1 / HEVC 解碼
    - vPro® 選項：透過 Intel AMT 實現遠端 BIOS 與系統還原
  - **Multi-I/O 與硬體可擴展性**
    - 雙機箱選項：
      - *Small（0～40 ℃）*：緊湊型 4 × HDMI 設計
      - *Large（0～55 ℃）*：延伸 I/O，額外 USB 與 COM 埠
    - M.2 擴充槽：支援無線連線
  - **軟體與 AI**
    - 穩定 CMS 串流與 Ready AI SDK 支援
    - SignageCMS 軟體支援零售廣告播放
    - iVision 支援人臉、人群、畫面凍結（screen-freeze）分析
  - **安裝與散熱**
    - 19mm 輕薄，易於 IT/OT 室內空間安裝
    - 可安裝於電視後方或有限空間
    - Wall mount、Vesa mount，附 Din Rail 支架
    - 無風扇 / 主動散熱選項：靜音運轉，24/7 可靠性
  
  ## 應用場景（Applications）
  - Casino, Table Gaming（賭場、桌面博弈）
  - Hospitality, Hotel Wall（飯店、酒店牆面）
  - Retail, Slim Art-Signage（零售、細框藝術看板）
  
  ## 資源連結（Materials，掃 QR Code）
  - Product Page（產品頁面）
  - Video（影片）
  - Case Study（案例研究）
  
  ## 品牌
  - Advantech
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_07_r106c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_08_r107c1** (Row 107, Col 1, 1437x807): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_08_r107c1.png)
    # ARK-3534 & ARK-3533 產品重點摘要
  
  ## 產品定位
  - **型號**：ARK-3534、ARK-3533
  - **定位**：High Performance Industrial Edge AI Platform（高效能工業邊緣 AI 平台）
  - **平台**：Powered by Intel® Bartlett Lake-S
  - **應用訴求**：Built for Real-Time AI & Automation
  - **上市時間**：兩款皆 **Coming Soon in July**（7 月即將推出）
  
  ## 核心規格
  - **CPU 架構**：Hybrid & P-Core Only｜Up to 24 Cores｜UHD 770 Graphics
  - **記憶體**：DDR5 Memory，Up to 96GB，5600 MT/s（Max Memory Support 96GB）
  - **網路**：Triple 2.5GbE LAN，High-Speed Networking
  - **設計**：Rugged Design，Fanless，Wide Temp，9～36V DC Input
  - **安全**：TPM 2.0 Security，Trusted Platform
  
  ## 擴充規格
  - 2x PCIe Slots (x16 / x4)
  - Up to 4x USB 3.2 High-Speed
  - 2x COM，2x CANBus or 165° Drive Bay
  - 5G / LTE & Wi-Fi Expansion
  - PCI Expansion（**僅 ARK-3534**）
  
  ## 支援 CPU 清單（Intel® Bartlett Lake-S，Will be updated in July）
  | CPU Model | Hybrid / P-Core Only | Cores / Threads | Max Turbo Frequency | L3 Cache | TDP |
  |---|---|---|---|---|---|
  | Core 7 251E | Hybrid | 24C32T | 5.5GHz | 36MB | 65W |
  | Core 9 273PE | P Core only | 12C24T | 5.2GHz | 36MB | 65W |
  | Core 5 223PE | P Core only | 8C16T | 5.4GHz | 24MB | 65W |
  
  > \* More CPU models will be added.（後續將新增更多 CPU 型號）
  
  ## Case Study：ABB — AI Detection in Robotic Arm
  - **合作對象**：ABB
  - **應用**：AI-powered detection 實現即時視覺檢測、物件識別與精準操作
  - **效益**：
    - Improves Accuracy（減少人為錯誤）
    - Boosts Efficiency（優化自動化）
    - Ensures Quality（更好的控制與可靠性）
  - **系統架構流程**：
    1. ARK-3534 / ARK-3533
    2. Robot Arm（Serial Port / LAN Port）
    3. AI Detect（**RTX-2000EA**）
    4. Image Collect（10GbE x 2）
  
  ## 環境與認證
  - **DC 輸入**：9～36V DC Wide Input
  - **工作溫度**：-20～60°C Operating Temp.
  - **設計**：Fanless Design，Silent & Reliable
  - **安全**：TPM 2.0 Security
  - **認證標章**：CE、FC、CB、UL、CCC、BSMI、ErP、UKCA
  
  ## 軟體與品牌
  - **軟體平台**：Powered by WISE-DeviceOn
  - **品牌**：ADVANTECH
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_08_r107c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_09_r134c18** (Row 134, Col 18, 1731x974): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_09_r134c18.jpg)
    # DS-054 產品摘要（AI-powered Digital Signage）
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品狀態 | In Development（開發中） |
  | 型號 | DS-054 |
  | 產品定位 | UHD 4K/8K Signage player with AMD Software: Adrenalin Edition |
  | 處理器 | AMD HawkPoint Processor，With RDNA 3 Cores |
  | 軟體套件 | iVisionSuite、AMD |
  | 機身高度 | 23mm |
  | Phase in | 2026 / 08 |
  | Longevity | 2036 / 08 |
  | 品牌 | ADVANTECH |
  
  ## Features
  
  ### Performance upgrade by RDNA 3™
  - AMD R8000 Series CPU + AMD RDNA™ GFX
  - Dual Channel DDR5-5600 for GFX Engine
  - (4x4K) H.265 或 (8K + 2x4K) Encode ability
  
  ### Build in Adrenalin Edition for easy Signage Setup
  - 2X2, 1x3, 1x2 Screen Combine mode，and bezel adjust UI support
  - SignageCMS software support for advertisement of Retail
  
  ### New IT Level OOB Support, and OT level EDID support
  - EDID function, visual value, and shorten the TV exchange efforts
  - Unattended Area Access：Allxon out-of-band control support by OEM
  
  ### 23mm, the Slimmest AMD-PC for Limited space
  - Easy installing behind TV Wall, or in limited space
  - Wall mount and Rack mount support in IT Room
  
  ## Applications
  - Casino, Table Gaming
  - Retail TV-Wall
  - IT-Control Center
  
  ## Materials
  | 資源 | 狀態 |
  |---|---|
  | Product Page | Coming Soon |
  | Press Release | Coming Soon |
  | eBook | 提供 QR Code |
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_09_r134c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_10_r135c1** (Row 135, Col 1, 1437x800): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_10_r135c1.png)
    # ARK-3535 產品關鍵資訊
  
  ## 產品定位
  - **型號**：ARK-3535
  - **定位**：Edge Computing Performance（邊緣運算）
  - **品牌**：ADVANTECH
  
  ## Edge Computing 效能
  - BGA 搭載 AMD® Ryzen Hawk Point（**8640U / 8845HS**）
  - 整合 **16 TOPS NPU**，總算力 **38 TOPS**
  - 支援 **DDR5** 與 **NVMe SSD**
  - 可選 **PCIe x16**（PCIe x8 signal）kit
  
  ## 豐富 I/O 與整合性
  - 1 x GbE LAN (OOB)
  - 3 x 2.5 GbE
  - 4 x USB3.2
  - 4 x USB2.0
  - 6 x COM
  - 1 x Audio
  - 2 x HDMI
  - Remote switch
  - 2 x CANBus
  - 16bit GPIO
  - 1 x USB Type-C w/ ALT mode (DP) & 5V-3A
  - M.2 2280 B key for NVMe SSD
  - M.2 2230 E key for WiFi module
  
  ## 遠端管理與安全
  - **DeviceOn**：裝置資訊管理
  - **EdgeBMC**：OOB（Out-of-Band）管理
  - Cyber security：通過 **IEC 62443-4-2** pre-certified
  
  ## 認證（Certifications）
  - CE、FCC、UL、CCC、（BSMI 標誌）
  - WW Certifications Completed：CE, FCC, Class B, CB, UL, CCC, BSMI, EPD, KCC
  
  ## 8000 Series SoC（RYZEN™ EMBEDDED）
  - 次世代高效能 **4nm SoC**
  - "Zen 4" x86 CPU + **RDNA 3** Radeon™ Graphics
  - **XDNA** Neural Processing Unit（AI 推論）
  - 封裝：**FP7r2 BGA**
  - **MP 日期：2026 / June**
  
  ## 邊緣智慧三大主軸
  | 主軸 | 內容 |
  |---|---|
  | Security Management Ready | DeviceOn, EdgeBMC, OOB, TPM 2.0, IEC 62443 |
  | AI Versatile I/O Expansions | NPU 16 TOPS / 總計 38 TOPS, TSN Modules (PCIe) |
  | WW Certifications Completed | CE, FCC, Class B, CB, UL, CCC, BSMI, EPD, KCC |
  
  ## Built for Edge Intelligence（支援技術/介面）
  - NPU
  - HAILO
  - GPU
  - EdgeAI SDK
  - DDR5
  - NVMe SSD
  - USB Type-C DP ALT MODE
  - AMD RDNA 3
  
  ## 產品訴求（底部）
  | 訴求 | 說明 |
  |---|---|
  | Reliability | Industrial-grade design for demanding environments |
  | Expandability | Flexible I/O and expansion for diverse applications |
  | Longevity | Long product life cycle and global support |
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_10_r135c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_11_r161c1** (Row 161, Col 1, 1430x783): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_11_r161c1.png)
    # Advantech Core Ultra Series 3 Edge AI Controllers
  
  **標語：** Two Form Factors. One Platform. Infinite Possibilities.
  
  ## Intel® Core Ultra Series 3 平台特色
  
  | 特色 | 規格/數據 | 說明 |
  |---|---|---|
  | AI 效能 | **40 TOPS** | NPU 5 + iGPU，Up to 40 TOPS |
  | Real-Time Ready | TCC / TSN Support | 確保確定性效能 (Deterministic Performance) |
  | 效能提升 | **Up to 27%** | 相比前一代 (Compared to previous generation) |
  
  ## 產品型號與規格
  
  | 型號 | 狀態 | 形式 | 產品定位 | 關鍵特色 |
  |---|---|---|---|---|
  | **ARK-1252** | Coming soon | Din-Rail Fanless | Din-Rail Fanless Edge Computer，搭載 Intel® Core Ultra Series 3 | Din-Rail Mount、USB Type C Support、Dual PoE Option、Remote Mgmt. DeviceOn & EdgeBMC |
  | **ARK-2233** | Coming soon | Low Profile | Low Profile Edge AI Controller，搭載 Intel® Core Ultra Series 3 | Low Profile 1U Design、Rich I/O Options、Modular I/O Expansion、User Friendly Maintenance |
  
  ## 應用場景 (Applications)
  
  - Factory Automation（工廠自動化）
  - Machine Equipment（機械設備）
  - Industrial Kiosk（工業資訊站）
  - Smart Infrastructure（智慧基礎設施）
  - Energy Storage Systems（儲能系統）
  - AI Vision Solutions（AI 視覺解決方案）
  
  > 備註：本簡報未提供 MP/EOL/Phase-in 日期、價格、替代型號與組織人名欄位。
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_11_r161c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_12_r162c18** (Row 162, Col 18, 1736x975): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_12_r162c18.jpg)
    # Advantech DS-380 產品摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | DS-380 |
  | 狀態 | In Development（開發中） |
  | 產品定位 | AI-powered Digital Signage / Durable 8K Digital Signage System Built for Outdoor Environments |
  | 平台 | Intel Core Ultra 5 series |
  | Phase in | 2026 / 2 |
  | Longevity | 2033 / 12 |
  | 品牌 | ADVANTECH |
  
  ## Features
  
  ### Powerful Performance for Next-Gen Computing
  - Intel® Core™ Ultra 5 Processor，up to 28 W
  - Support DDR5 5600 MHz，up to 48GB
  - 結合高效能 GPU 與 NPU，提供出色視覺與智慧 AI
  
  ### Empowering Integration with Rich I/O Options
  - 4 x HDMI 4K Display（HDMI 1 支援 8K）
  - 2x 2.5GbE, 2x USB 3.2 Gen1x1, 2x USB 2.0, 1x COM (RS-232), 1x IR Jack
  - 1 x Function Button for EDID
  - Dual M.2 expansion – NVMe 效能與無線彈性
  
  ### System Integration & Compatibility
  - 支援 Windows 11/10 IoT LTSC 與 Ubuntu 24.04 LTS
  - 具 TPM2.0 安全防護
  - 透過 SUSI API 強化軟體能力
  
  ### Rugged design, versatile functionality
  - 耐用 fanless 設計，適用嚴苛戶外空間
  - 寬溫範圍內穩定運作
  - 內建 HW-EDID 確保一致顯示識別與順暢整合
  
  ## Applications
  - Outdoor Signage
  - Video Wall
  - DooH Kiosk
  
  ## Materials（QR Code 資源）
  - Product Page
  - Press Release
  - eBook
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_12_r162c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_13_r187c1** (Row 187, Col 1, 1445x812): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_13_r187c1.png)
    # ARK IEC 62443 Pre-Certified Solutions
  
  **標語**：Secure by Design. Certified for Trust. Ready for CRA.
  **品牌**：ADVANTECH｜合規標章：CRA Compliant（EU Cyber Resilience Act）
  
  ---
  
  ## 合規金字塔架構（由下至上）
  
  | 層級 | 名稱 | 內容/標章 |
  |---|---|---|
  | 1（基礎） | IEC 62443-4-2 PRE-CERTIFIED HARDWARE (FOUNDATION) | IEC 62443-4-2 Pre-Certified、TPM 2.0、Secure Boot & BIOS、Ubuntu LTS / Windows IoT |
  | 2 | SBOM & CVE MONITORING | with ONEKEY |
  | 3 | GAP ANALYSIS & COMPLIANCE ALIGNMENT | 驗證機構：DEKRA、BUREAU VERITAS、SGS |
  | 4（頂層） | CRA COMPLIANCE | 滿足 EU CRA 要求，取得全球市場准入 |
  
  ---
  
  ## 認證配置（Certified Configuration）
  
  - **型號**：ARK-3534
  - **認證**：IEC 62443-4-2 BV Certified（Bureau Veritas，Verification of Conformity，**BV CERTIFIED IN 2024**）
  - **規格清單**：
    - TPM 2.0
    - Secure BIOS
    - Ubuntu 22.04 LTS
    - Trellix
    - IEC 62443-4-2
  
  ---
  
  ## IEC 62443-4-2 Pre-Certified 產品組合（時間軸）
  
  | 型號 | 產品類型 | 認證日期 |
  |---|---|---|
  | ARK-1222 | Compact DIN-rail Edge Computer | Dec. 2025 |
  | ARK-1251 | Compact Fanless Edge Computer | Feb. 2026 |
  | ARK-3535 | Compact Fanless Edge Computer | Aug. 2026 |
  
  > 備註：三款產品圖示上均標有 IEC 62443-4-2 Pre-Certified 盾形徽章。
  
  ---
  
  ## Trusted Partners（驗證/合作機構）
  
  - DEKRA
  - BUREAU VERITAS（Shaping a World of Trust）
  - SGS
  
  ---
  
  ## Powered by ONEKEY（功能模組）
  
  - SBOM Transparency
  - CVE Monitoring
  - Vulnerability Management
  - Automated Reporting
  
  ---
  
  ## EU CRA Timeline（法規時程）
  
  | 日期 | 事件 |
  |---|---|
  | Sep. 11, 2026 | Reporting Obligation（報告義務） |
  | Dec. 11, 2027 | Mandatory Compliance（強制合規） |
  
  **關聯法規**：EU Cyber Resilience Act
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_13_r187c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_14_r191c18** (Row 191, Col 18, 1735x973): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_14_r191c18.jpg)
    ## 產品識別
  - **型號**：DS-281
  - **狀態**：In Development（開發中）
  - **分類**：SDM-Large（Smart Display Module）
  - **平台**：Intel Panther Lake（Intel Core Ultra 5）
  - **產品定位**：8K Smart Modular Signage Solutions / AI-Powered Smart Displays
  - **品牌**：ADVANTECH（研華）
  
  ## 時程
  | 項目 | 日期 |
  |---|---|
  | Phase in | 2026/10 |
  | Longevity | 2036/12 |
  
  ## 規格（Cutting-Edge Specifications）
  - **處理器**：Intel® Core™ Ultra 5 Panther Lake H Xe12 Processor
  - **記憶體**：DDR5 SO-DIMM 7200MHz，最高 96GB
  - **AI 效能**：最高 180 TOPS（CPU+NPU+iGPU）
  
  ## I/O（Powerful I/O, Simple Integration）
  - **獨立三螢幕**：Front I/O 1 x DP1.4；Gold Finger 1 x HDMI2.1 + 1 x DP1.4
  - **最大解析度**：7680 x 4320 @ 60Hz
  - **網路/USB**：1x 2.5GbE，2x USB 3.1 Gen1
  - **擴充鍵位**：M.2 M key（儲存）、E key（Wifi/BT 連線）
  
  ## 嵌入式軟體（Embedded Software）
  - 支援 Windows 11 LTSC 與 Ubuntu 24.04 LTS
  - 安全防護：TPM2.0 與 BIOS boot guard
  - Intel vAMT 整合
  
  ## compact 設計與彈性（Compact Design）
  - 無縫整合現有 Large Format Displays，支援 SMD
  - 操作溫度：0 至 55°C；電源輸入：12V DC
  - 尺寸：175 x 100 x 20mm
  
  ## 應用場景（Applications）
  - **PIS**（乘客資訊系統）
  - **Retails**（零售）
  - **Workspace**（辦公空間）
  
  ## 材料資源（Materials）
  | 資源 | 狀態 |
  |---|---|
  | Product Page | Coming Soon |
  | Press Release | Coming Soon |
  | eBook | Coming Soon |
  
  > 備註：本簡報未提供價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_14_r191c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_15_r214c1** (Row 214, Col 1, 1436x810): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_15_r214c1.png)
    # Advantech — From Boards to Edge Computers
  **主張：Empowering Embedded PC with Speed**
  
  ## 三大核心賣點
  - **Flexible Adaptation**：支援 3.5"、mITX、mATX、MIOe、AIMB 主機板，彈性對應多元硬體需求
  - **Scalable Edge Computing**：從 CPU 到 GPU，提供即時處理，滿足嚴苛 Edge 應用
  - **Faster Time-to-Market**：標準化機箱(1U 至 3U+)，免工具組裝(tool-less)，快速部署
  
  ## 應用場景
  - Factory Equipment（工廠設備）
  - KIOSKs（自助 kiosks，含 Self-Order Kiosk）
  - Medical Analysis（醫療分析）
  
  ## 產品系列規格
  
  | 系列 | 型號 | 主機板/板型 | TDP | 機箱型號 | 擴充/電源 |
  |---|---|---|---|---|---|
  | **Compact Series** | EPC-M | 3.5"SBC, MIO-5 Series | 4.5–28W | 1U+, Compact | M.2/mPCIe ; Adaptor |
  | **Thin Series** | EPC-T2000 | Mini-ITX, AIMB-2 Series | up to 35W | 1U, Slim Type | M.2/mPCIe ; Adaptor |
  | **Thin Series** | EPC-T4000 | Mini-ITX, AIMB-2 Series | up to 35W | 1U, Slim Type | M.2/mPCIe ; Adaptor |
  | **Performance Series** | EPC-B2000 | Mini-ITX, AIMB-2 Series | up to 65W | 2U+, Expansion Type | PCIe 1 Slot ; 150W/350W/500W PSU |
  | **Performance Series** | EPC-B3000 | Micro-ATX, AIMB-5 Series | up to 65W | 3U+, Expansion Type | PCI/PCIe up to 4 Slots ; 350W/500W/850W PSU |
  
  > 註：圖中未提供 MP/EOL/Phase-in 日期、價格/百分比趨勢、替代型號與組織人名。
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_15_r214c1 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_16_r220c18** (Row 220, Col 18, 1730x968): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_16_r220c18.jpg)
    ## 產品基本資訊
  
  | 項目 | 內容 |
  |---|---|
  | 機型 | DS-540 |
  | 狀態 | In Development（開發中） |
  | 機密等級 | Proprietary |
  | 產品定位 | Edge Mount System for Kitchen Display Performance |
  | 處理器系列 | Intel® Processor N series |
  | Phase in | 2026 / 10 |
  | Longevity | 2033 / 10 |
  
  ## Features
  
  ### Optimized Specifications for Peak Performance
  - Intel® Processor N series (Twin Lake N150, TDP: 6W) Pin to Pin Alder N / Amston Lake
  - Intel® UHD high performance graphic
  - DDR5 SO-DIMM 4800MHz, up to 16GB
  
  ### Enhanced connectivity for all your accessories
  - Dual Display：1 x HDMI 2.1 TMDS + 1 x VGA
  - Rich I/O：1 x 2.5GbE, 4 x USB 3.2 Gen1, 2 x RS-232, 1 x Audio, 1 x Terminal Block
  - M.2 M key for storage and E key for Wifi/BT connectivity
  
  ### Streamline Development with Embedded Software
  - Window10 LTSC & Ubuntu24.04 LTS supported
  - Integrated Multi-Device Synchronization and User-Friendly Interface
  - Instant Order Updates, Smooth Integration, and High System Reliability
  
  ### Reliable Partner in Kitchen Operations
  - IP40 Protection — Reliable Defense Against Dust and Debris
  - 0 to 50°C of operating temperature and flexible power input 12-24V DCIN
  - Dimension：190 x 160 x 35mm
  
  ## Applications
  - Kitchen Display System
  - MENU Board
  - Order Kiosk
  
  ## Materials
  | 資源 | 狀態 |
  |---|---|
  | Product Page | Coming Soon |
  | Press Release | Coming Soon |
  | eBook | Coming Soon |
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_16_r220c18 -->
- **slides_and_charts_EBC_DS_EBC_DS_slide_17_r241c1** (Row 241, Col 1, 1428x807): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EBC_DS/EBC_DS_slide_17_r241c1.png)
    ## Product Roadmap（Advantech）
  
  ### 圖例
  - **狀態色標**：🟥 Available（可供貨）｜🟦 Developing（開發中）｜⬜ Planning（規劃中）
  - **MP Time**：🔴 量產時間標籤
  - **溫度範圍**：🟦 0～40/45°C｜🟪 0～50/55°C
  - **圖示**：❄ Fanless（無風扇）｜🌀 A1+（風扇）
  
  ---
  
  ### B3000 – Expansion（3U+）
  
  | 型號 | 狀態 | 關鍵規格 | MP/日期 |
  |---|---|---|---|
  | **EPC-B3000** | Available | Chassis for AIMB 5 series；Low-Profile/Full-height expansion；Front: 4x USB, 4x COM, FAN；500Lx420Wx185H mm | — |
  | **EPC-B3522** | Available | AMD RYZEN 9 5950X；HDMI, DP, VGA, PCIe x16, 2x PCIe4；4x GbE, 11x USB, 6x COM；500W PSU, 0~40°C | — |
  | **EPC-B3588** | Available | Intel 12/13/14th gen, AIMB-588；HDMI, 2x DP, PCIe16, 2x PCIe4；2x GbE, 13x USB, 6x COM；500W PSU, 0~40°C | — |
  | **EPC-B3508** | Available | Intel 12/13/14th gen, AIMB-508；HDMI, DP, PCIe16, PCIe4, 2x PCI；2x GbE, 14x USB, 9x COM；350W PSU, 0~40°C | — |
  
  ### B2000 – Expansion（2U+）
  
  | 型號 | 狀態 | 關鍵規格 | MP/日期 |
  |---|---|---|---|
  | **EPC-B2000H** | Available | Chassis for AIMB 2 series, 3U+ ver.；Full-height PCIE Card expansion；Front: 4x USB, 4x COM, FAN；275x250x133 mm | — |
  | **EPC-B2710H** | Developing | Intel Core 2 series, AIMB-2710；HDMI, 2x DP, PCIe x16 Gen5, FH；2x GbE, 8x USB, 6x COM；350W PSU, 0~40°C | **Sep,26** |
  | **EPC-B2000N** | Available | Chassis for AIMB 2 series 2U+ ver.；Low-Profile PCIE expansion；Front: 4x USB, 4x COM, FAN；255x250x98 mm | — |
  | **EPC-B2278** | Available | Intel 12th Desktop CPU, AIMB-278；HDMI, 2x DP, PCIe x16 slot；2x GbE, 8x USB, 2x COM；350W PSU, 0~40°C | — |
  | **EPC-B2208** | Available | Intel 12/13/14th Gen., AIMB-208；HDMI, 2x DP, PCIe x16 slot；2x GbE, 10x USB, 6x COM；150W PSU, 0~40°C | — |
  | **EPC-B2210N** | Available 🌀 | AMD Ryzen 8000；HDMI, 2x DP, PCIe x16 Gen5；2x GbE, 8x USB, 6x COM；350W PSU, 0~40°C | **Sep,26** |
  
  ### T4000 – Slim（1U）
  
  | 型號 | 狀態 | 關鍵規格 | MP/日期 |
  |---|---|---|---|
  | **EPC-T5294** | Available 🌀🟪 | NVIDIA Thor T5000/T4000, 4x 25GbE (QSFP), 5GbE (RJ-45)；2x GbE, 6xUSB, USB-C, 6x COM；225x174x65 mm | — |
  | **EPC-T428A** | Developing | Intel 13 RPL-R, 35W；2x HDMI, M.2；2x GbE, 6x USB, 4x COM；12VDC, 0~45°C | **Jul,26** |
  | **EPC-T4218** | Available ❄🟪 | Intel EHL (J6412/J6413E)；HDMI, DP, 2x M.2；2x GbE, 8x USB, 6x COM；12 VDC, 0~45°C, SSD | — |
  | **EPC-T4219** | Available ❄🟪 | Intel ADL-N i3-N305/N97, AIMB-219；HDMI, DP(via USB-C), 2x M.2；2x GbE, 6xUSB, USB-C, 6x COM；12 VDC, 0~40°C | — |
  | **EPC-T4219B** | Available ❄🟪 | Intel Twin Lake by i3-N355, N150；HDMI, DP(via USB-C), 2x M.2；2x GbE, 6xUSB, USB-C, 6x COM；12VDC, 0~45°C | **Sep,26** |
  | **EPC-T4210** | Available 🌀 | AMD Ryzen 7 Pro 8000, 28W；HDMI, DP, 3x M.2；3x GbE, 6x USB, 4x COM；12VDC, 0~45°C | **Sep,26** |
  | **EPC-T4234** | Planning 🌀 | Intel Core Ultra Series 3 (25W)；HDMI, DP, 2x M.2；2x GbE, 6xUSB, 4x COM；12VDC, 0~45°C | **Feb,27** |
  
  ### M5000 – Compact
  
  | 型號 | 狀態 | 關鍵規格 | MP/日期 |
  |---|---|---|---|
  | **EPC-M5377** | Available ❄ | Intel 13th RPL-R Cori7/i5, MIO-5377；HDMI, DP, 3x M.2 expansions；2x GbE, 6xUSB, USB-C, 4x COM；12-24 VDC, 0~45°C | — |
  | **EPC-M5381** | Planning 🌀 | Intel Core Ultra Series 3 (15W)；HDMI, DP, 4x M.2 expansions；2x GbE, 6xUSB, 8 bit GPIO；12-24VDC, 0~45°C | **Mar,27** |
  
  ---
  
  ### 時間軸備註
  - **New Available**：左側現貨區
  - **2026**：含 Jul,26 / Sep,26 等 MP 節點
  - **2027 1H**：含 Feb,27 / Mar,27 等 MP 節點
  - 品牌：**ADVANTECH**
  <!-- VLM_DETAIL:slides_and_charts_EBC_DS_EBC_DS_slide_17_r241c1 -->

### Sheet: Arm (18 slides)
- **slides_and_charts_Arm_Arm_slide_01_r14c15** (Row 14, Col 15, 1921x1084): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_01_r14c15.jpg)
    # Advantech SoC Adoption Roadmap
  
  ## 圖例與狀態定義
  - **狀態標籤**：`MP`(深藍實線) / `Developing`(淺藍實線) / `Planning`(虛線框)
  - **標記**：`AI` = 含 AI/NPU 標記；`4K ULTRAHD` = 支援 4K 超高畫質
  - **時間軸**：2026(虛線分隔 MP/Developing 與 Planning 階段)
  - **Y 軸**：Performance(效能，由下而上遞增)
  
  ## 產品型號總表
  
  | 品牌 | 型號 | CPU/架構 | 製程 | 4K | AI | 狀態 |
  |---|---|---|---|---|---|---|
  | Rockchip | RK3399 | Cortex-A72 | 28 nm | ✓ | ✓ | MP |
  | NVIDIA | Xavier NX | Arm Core, GPU | 28 nm | ✓ | ✓ | MP |
  | NXP | i.MX 8QM | Cortex-A72, DSP | 28 nm | ✓ | ✓ | MP |
  | NXP | i.MX 8M Plus | Cortex-A53, NPU | 14 nm | ✓ | ✓ | MP |
  | Rockchip | RK3568 | Cortex-A55, NPU | 22 nm | ✓ | — | MP |
  | NXP | i.MX 8M | Cortex-A53 | 28 nm | ✓ | — | MP |
  | NXP | i.MX8M Mini | Cortex-A53 | 14 nm | — | — | MP |
  | Rockchip | RK3288 | Cortex-A17 | 45 nm | ✓ | — | MP |
  | NXP | i.MX 8X | Cortex-A35 | 28 nm | — | — | MP |
  | NXP | i.MX 8 ULP | Cortex-A35 | 28 nm | — | — | MP |
  | MediaTek | Genio 1200 | Cortex-A78, NPU | 6 nm | ✓ | ✓ | MP |
  | Rockchip | RK3588 | Cortex-A76, NPU | 6 nm | ✓ | — | MP |
  | Qualcomm | QCS 6490 | Arm v8, NPU | 6 nm | ✓ | ✓ | MP |
  | Qualcomm | X Elite/Plus | Arm v8, NPU | 4 nm | — | ✓ | MP |
  | Qualcomm | IQ9 | Arm v8, NPU | 4 nm | — | ✓ | Developing |
  | Rockchip | RK3576 | Cortex-A72, NPU | 8 nm | — | ✓ | MP |
  | NXP | i.MX95 | Cortex-A55, NPU | 8 nm | — | ✓ | MP |
  | NXP | i.MX93 | Cortex-A55, NPU | 8 nm | — | ✓ | MP |
  | Qualcomm | IQ10 | Arm v8, NPU | — | — | ✓ | Planning |
  | Qualcomm | IQ8 | 8-Core, 40 TOPS | — | — | ✓ | Planning |
  | NXP | i.MX952 | Cortex-A55, NPU | — | — | ✓ | Planning |
  | NXP | i.MX937 | Cortex-A55, NPU | — | — | ✓ | Planning |
  | Qualcomm | IQ2 | Quad-Core | — | — | — | Planning |
  
  ## 備註
  - 圖中未提供價格、百分比趨勢、MP/EOL/Phase-in 具體日期與替代型號欄位；時間僅以 2026 虛線區分階段。
  - 涉及品牌：MediaTek、NVIDIA、NXP、Qualcomm、Rockchip。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_01_r14c15 -->
- **slides_and_charts_Arm_Arm_slide_02_r14c28** (Row 14, Col 28, 1220x696): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_02_r14c28.jpg)
    # AI on Module（Advantech）
  
  **副標**：Modular AI solutions for diverse edge applications.
  
  ## 四大產品訴求
  - Standardized & Compact
  - NPU-powered On-device AI
  - Application-oriented Interfaces
  - Ready-to-Develop AI Environment
  
  ## 採用標準
  - OPEN STANDARD MODULE™（對應 AOM-2 / AOM-3）
  - SMARC module（對應 AOM-5/6，SMARC 2.2）
  
  ## 產品系列總表
  
  | 系列 | 產品名稱 | 尺寸 (mm) | 標準 |
  |---|---|---|---|
  | AOM-2 Series | AOM-Pico Solder-on OSM | 30 x 30 / 45 x 45 | Open Standard Module |
  | AOM-3 Series | AOM-Rugged RTXe B2B | 77 x 65 | Open Standard Module |
  | AOM-5/6 Series | AOM-Nano/Compact SMARC 2.2 | 82 x 50 / 82 x 80 | SMARC 2.2 |
  
  ## 評等（視覺星數，滿分 5）
  
  | 系列 | Space Utility | Power Efficiency | Ruggedness |
  |---|---|---|---|
  | AOM-2 (Pico) | ★★★★★ (5) | ★★★★★ (5) | ★★★★ (4) |
  | AOM-3 (Rugged RTXe) | ★★★ (3) | ★★★ (3) | ★★★★ (4) |
  | AOM-5/6 (Nano/Compact) | ★★★★ (4) | ★★★★ (4) | ★★★ (3) |
  
  ## 備註
  - 圖中未提供價格、MP/EOL/Phase-in 日期、替代型號與組織人名資訊。
  - 模組上可見品牌浮水印：ADVANTECH。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_02_r14c28 -->
- **slides_and_charts_Arm_Arm_slide_03_r15c1** (Row 15, Col 1, 1518x850): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_03_r15c1.jpg)
    # RISC Platform Adoption & Form-Factor Plan
  
  ## 座標軸定義
  - **縱軸 Performance**（由低至高）：Control → Computing → AI-Intense
  - **橫軸 Form-Factor**
  
  ## Form-Factor 分類（底部色條）
  | 區段 | Form-Factor |
  |---|---|
  | 左 | OSM Size-S/M/L |
  | 中 | SMARC |
  | 中 | COMe / -HPC / Proprietary |
  | 右 | MB/SBC/Box |
  
  ## 左區：General Computing
  | 產品型號 | 效能層級 | 平台/OS 標註 |
  |---|---|---|
  | i.MX93 | Control | yocto PROJECT |
  | IQ2 | Control | yocto PROJECT |
  | i.MX937 | Control | yocto PROJECT |
  | i.MX952 | Control | yocto PROJECT |
  | i.MX95 | Control/Computing 交界 | yocto PROJECT |
  | Q6 | Computing | Ubuntu / Windows |
  | IQ-X | Computing | Ubuntu / Windows |
  | IQ9 | AI-Intense | Ubuntu |
  | MTK N1A | AI-Intense | 標註：SMARC or COMe |
  | IQ 10 | AI-Intense | 標註：COM-HPC Mini or Proprietary |
  
  ## 右區：Vertical Oriented
  | 產品型號 | 效能層級 | 平台/OS 標註 |
  |---|---|---|
  | i.MX937 | Control | yocto PROJECT |
  | i.MX952 | Control | yocto PROJECT |
  | Q6 | Computing | Ubuntu / Windows |
  | IQ-X | Computing | Ubuntu / Windows |
  | IQ9 | AI-Intense | Ubuntu |
  | MTK N1A | AI-Intense | — |
  | IQ 10 | AI-Intense | — |
  | AGX Thor | AI-Intense | — |
  | AGX Orin | AI-Intense/Computing | — |
  | Orin NX | Computing | — |
  | Orin Nano | Computing | — |
  
  ## 標註對照（Callout）
  - **IQ 10** → COM-HPC Mini or Proprietary
  - **MTK N1A** → SMARC or COMe
  - 左區整體標註 → **General Computing**
  - 右區整體標註 → **Vertical Oriented**
  
  ## OS / 生態圖示
  - Ubuntu（橙色圓形 logo）
  - Windows（四格視窗 logo）
  - yocto PROJECT（文字 logo）
  
  ## 備註
  - 圖中未出現 MP/EOL/Phase-in 日期、價格或百分比趨勢數據、替代型號對照表、組織人名。
  - 晶片廠牌圖示包含 Qualcomm Dragonwing（IQ 系列）、MediaTek Genio（MTK N1A）、NXP（i.MX 系列）、NVIDIA（AGX/Orin 系列）。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_03_r15c1 -->
- **slides_and_charts_Arm_Arm_slide_04_r46c1** (Row 46, Col 1, 1518x854): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_04_r46c1.jpg)
    ## RISC Modular Roadmap (excluded RK)
  
  ### 圖例說明
  - **狀態**：🔴 Available｜🔵 Developing｜⚪ Planning
  - **溫度範圍**：🟦 -20~70°C｜🟪 -20~80°C｜🟥 -40~85°C
  - **圖示**：⚙️ = Fanless SKU｜▦ = 網格/SKU 標記
  - **時間軸**：Now Available → 2026 → 2027
  
  ### COMe-/HPC
  | 型號 | 平台 | 狀態 | 日期 | 圖示 |
  |---|---|---|---|---|
  | AOM-Mxxx | Qualcomm IQ10 | ⚪ Planning | Q4'26 | ⚙️ |
  | AOM-Mxxx | MTK Genio Ultra N1A | ⚪ Planning | Q4'26 | ⚙️▦ |
  
  ### SMARC（82 x 80）
  | 型號 | 平台 | 狀態 | 日期 | 圖示 |
  |---|---|---|---|---|
  | AOM-6731 | Qualcomm IQ-X | 🔴 Available | Now | ⚙️▦ |
  | AOM-6741 | Qualcomm IQ9 | 🔵 Developing | Q1'27 | ⚙️ |
  
  ### SMARC（82 x 50）
  | 型號 | 平台 | 狀態 | 日期 | 圖示 |
  |---|---|---|---|---|
  | AOM-5721 | QCS6490/5430 | 🔴 Available | Now | ⚙️▦ |
  | ROM-5721 | i.MX8M Mini | 🔴 Available | Now | — |
  | ROM-5722 | i.MX8M Plus | 🔴 Available | Now | — |
  | AOM-5521 | i.MX95 | 🔴 Available | Now | — |
  | AOM-5522 | NXP i.MX952/937 | ⚪ Planning | Q3'26 | — |
  | AOM-5511 | Qualcomm IQ2390 | ⚪ Planning | TBD | — |
  
  ### OSM（Size-L）
  | 型號 | 平台 | 狀態 | 日期 | 圖示 |
  |---|---|---|---|---|
  | AOM-2721 | QCS6490 | 🔴 Available | Now | ⚙️▦ |
  | ROM-2820 | NXP i.MX93 | 🔴 Available | Now | — |
  | AOM-2521 | NXP i.MX95 | 🔴 Available | Now | — |
  
  ### OSM（Size-M）
  | 型號 | 平台 | 狀態 | 日期 | 圖示 |
  |---|---|---|---|---|
  | AOM-2xxxx | NXP i.MX952/937 | ⚪ Planning | Q3'26 | — |
  | AOM-2xxxx | Qualcomm IQ2930 | ⚪ Planning | TBD | — |
  
  ### OSM（Size-S）
  | 型號 | 平台 | 狀態 | 日期 | 圖示 |
  |---|---|---|---|---|
  | ROM-2620 | NXP i.MX8 ULP | 🔴 Available | Now | — |
  
  ### 備註
  - 平台供應商彙整：Qualcomm（IQ-X / IQ9 / IQ10 / IQ2390 / IQ2930 / QCS6490 / QCS6490/5430）、NXP（i.MX8M Mini / i.MX8M Plus / i.MX95 / i.MX952/937 / i.MX93 / i.MX8 ULP）、MTK（Genio Ultra N1A）。
  - 日期標籤僅出現 Q4'26、Q1'27、Q3'26、TBD；其餘 Available 項目對應 Now Available。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_04_r46c1 -->
- **slides_and_charts_Arm_Arm_slide_05_r47c28** (Row 47, Col 28, 1210x676): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_05_r47c28.jpg)
    ## RISC-CN Products Roadmap
  
  ### 狀態圖例
  - **平台狀態（右上角）**：MP（實心藍）／Developing（實心青）／Planning（虛線灰）
  - **產品框線**：實線紅框＝Available；虛線紅框＝Planning
  - **縱軸**：Performance（由上而下遞減）
  
  ### Platform 平台規格
  | Platform | 狀態 | 規格 |
  |---|---|---|
  | RK3688 | Planning（虛線灰） | 8*A730+4*A520，32 TOPS，LLM/VLM |
  | RK3668 | Developing（虛線青） | 4*A730+6*A530，16TOPS，LLM/VLM |
  | RK3588 | MP | Cortex-A76，NPU |
  | RK3576 | MP | Cortex-A72，NPU |
  | RK3399 | MP | Cortex-A72 |
  | RK3572 | Planning（虛線灰） | Cortex-A72，NPU |
  | RK3568 | MP | Cortex-A55，NPU |
  | Allwinner T536 | MP | Cortex-A55，NPU |
  
  ### 產品矩陣（依平台）
  | Platform | Computer-on-module | Single Board Computer | Robotic/Vehicle | Energy |
  |---|---|---|---|---|
  | RK3668 | — | — | ASR-A505 4" SBC（Planning，Q1'27）；AFE-A505 Edge AI Box（Planning，Q1'27） | — |
  | RK3588 | ROM-6881 Full size SMARC 2.1；AOM-3821 RTXe Rugged B2B | — | ASR-A501 4" SBC；AFE-R761 Edge AI Box | — |
  | RK3576 | AOM-3841 RTXe Rugged B2B；AOM-5841 Half Size SMARC 2.1（Q3'26） | RSB-4710 3.5" SBC；RSB-3710 2.5" SBC | — | — |
  | RK3399 | ROM-5780 Half Size SMARC 2.1 | — | — | — |
  | RK3572 | AOM-3842 RTXe Rugged B2B（Planning，Q4'26）；AOM-5842 Half Size SMARC 2.1（Planning，Q4'26） | RSB-4820 3.5" SBC（Planning，Q3'26） | — | — |
  | RK3568 | ROM-5880 Half Size SMARC 2.1 | RSB-4810 3.5" SBC | — | AFE-E630 Edge Box PC；AFE-E620 Edge Box PC（Q3'26） |
  
  ### 關鍵日期彙整
  - **Q1'27**：ASR-A505、AFE-A505（Planning）
  - **Q3'26**：AOM-5841、RSB-4820（Planning）、AFE-E620
  - **Q4'26**：AOM-3842、AOM-5842（Planning）
  
  ### 備
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_05_r47c28 -->
- **slides_and_charts_Arm_Arm_slide_06_r49c15** (Row 49, Col 15, 1195x676): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_06_r49c15.jpg)
    # RISC SBC, MB, Box Roadmap
  
  ## 圖例
  - **狀態**：🔴 Available｜🔵 Developing｜⚪ Planning
  - **溫度範圍**：🟦 -20~70°C｜🟪 -20~80°C｜🟥 -40~85°C
  - **Fanless SKU**：有 Fanless 圖標標記
  - **星號 (★)**：替代/推薦型號標記
  
  ## Box（82 x 80）
  
  | 型號 | SoC | 狀態 | 備註 |
  |---|---|---|---|
  | AIR-055 | Qualcomm IQ9 | Available | Fanless |
  | EPC-T5294 | Jetson Thor T5000 | Available | Fanless |
  | AIR-075 | Jetson Thor T5000 | Available | Fanless |
  | AFE-A702 | Jetson Thor T5000 | Available | Fanless |
  | AFE-A503 | Qualcomm IQ9 | Available | Fanless |
  | EPC-R3720 | NXP i.MX8M Plus | Available | ★ |
  | DS-011 | Qualcomm Q6 | Available | Fanless |
  | EPC-R7300 | Jetson Orin NX/Nano | Available | Fanless, ★ |
  | EPC-R7400 | Jetson Orin 2 | Planning | Fanless, **Q4'26** |
  
  ## MB（µITX）
  
  | 型號 | SoC | 狀態 | 備註 |
  |---|---|---|---|
  | AIMB-294 | Jetson Thor T5000 | Available | Fanless |
  | ASR-A702 | Jetson Thor T5000 | Available | Fanless, ★ |
  | AIMB-293 | Qualcomm IQ-X | Developing | Fanless, **Q3'26** |
  
  ## SBC
  
  ### 4"
  | 型號 | SoC | 狀態 | 備註 |
  |---|---|---|---|
  | ASR-A501 | Rockchip RK3588 | Available | Robot |
  | AFE-E420 | NXP i.MX93 | Available | EVSE |
  | ASR-A503 | Qualcomm IQ9 | Available | Fanless |
  | AOM-A504 | Qualcomm IQ10 | Planning | Fanless, **Q4'26** |
  
  ### 3.5"
  | 型號 | SoC | 狀態 | 備註 |
  |---|---|---|---|
  | RSB-4710 | Rockchip RK3399 | Available | |
  | MIO-5355 | Qualcomm Q6 | Available | |
  | RSB-4220 | TI Sitara AM3352 | Available | |
  | RSB-4411 | NXP i.MX6 | Available | |
  | RSB-4810 | Rockchip RK3568 | Available | |
  
  ### Pico-ITX
  | 型號 | SoC | 狀態 | 備註 |
  |---|---|---|---|
  | RSB-3710 | Rockchip RK3399 | Available | |
  | RSB-3810 | MTK i1200 | Available | Fanless |
  | RSB-3720 | NXP i.MX8M Plus | Available | |
  | RSB-3730 | NXP i.MX8M Mini | Available | Fanless |
  | ASR-D501 | Qualcomm Q6 | Developing | Drone, **Aug-26** |
  | MIO-2365 | QCS6490/5430 | Planning | **TBD** |
  
  ## 時間軸
  - **Now Available**：AIR-055、EPC-T5294、AIR-075、AFE-A702、AFE-A503、EPC-R3720、DS-011、EPC-R7300、AIMB-294、ASR-A702、ASR-A501、AFE-E420、RSB-4710、MIO-5355、RSB-4220、RSB-4411、RSB-4810、RSB-3710、RSB-3810、RSB-3720、RSB-3730
  - **2026**：AIMB-293 (Q3'26)、ASR-D501 (Aug-26)
  - **2027**：EPC-R7400 (Q4'26)、AOM-A504 (Q4'26)、MIO-2365 (TBD)
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_06_r49c15 -->
- **slides_and_charts_Arm_Arm_slide_07_r79c1** (Row 79, Col 1, 1191x675): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_07_r79c1.jpg)
    ## OSM Roadmap（AOM-Pico 系列）
  
  ### 圖例
  - **狀態**：Available（紅）／Developing（藍）／Planning（灰）
  - **時間標記**：MP Time（紅底）、Kick off Time（灰底）
  - **溫度範圍**：-20~70°C（藍）、-20~80°C（粉）、-40~85°C（紅）
  - **散熱**：Fanless（有／無圖示）
  - **時間軸**：New Available → 2026
  
  ### 產品規格總表
  
  | 型號 | 狀態 | 尺寸 | DMIPS | CPU / 核心 | GPU / 加速器 | ISP / 影像 | 網路 / 介面 | 軟體 / OS | 備註 |
  |---|---|---|---|---|---|---|---|---|---|
  | **AOM-2721** | Available | Size-L (45×45 mm) | 100,000 | Qualcomm QCS6490, 8x cores | 3D GPU, VPU, 12 TOPS, GenAI & LLM | RGB-IR ISP | Pre-tinned & optional BGA | Win11, Ubuntu, Yocto, Android | — |
  | **AOM-2521** | Available | — | 34,236 | NXP i.MX95 A55 6x cores | 3D GPU, VPU, 8 eTOPS* | RGB-IR ISP | 10GbE, 2GbE, 2x CAN-FD | Yocto | — |
  | **AOM-2522** | Developing | — | 21,566 | NXP i.MX952 A55 4x/2x cores | 3D GPU, VPU, 2 eTOPS* | RGB-IR ISP | 2.5GbE, 1GbE, 2x CAN-FD | Yocto | **Q3'27**（MP Time） |
  | **ROM-2820** | Available | — | 10,778 | NXP i.MX93, A55 2x cores | — | — | 2 x GbE, 2 x Display, 1.8 eTOPS* | Yocto | — |
  | **ROM-2660** | Available | Size-S (30×30 mm) | CPU：2,848 | NXP i.MX 8ULP, A35 2x cores | — | — | Ultra-low Power (< 1W) | Yocto | — |
  
  ### 註腳
  - **eTOPS\***：Equivalent TOPS — AI 效能指標，為多項 benchmark 平均值，相對於 i.MX 8M Plus 基線。
  - 標準：Open Standard Module™（OSM）。
  - 廠商：**ADVANTECH**。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_07_r79c1 -->
- **slides_and_charts_Arm_Arm_slide_08_r79c15** (Row 79, Col 15, 1787x993): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_08_r79c15.jpg)
    # AOM-2521 產品摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | AOM-2521 |
  | 模組規格 | SGeT OSM 1.1 Size-L |
  | 處理器 | NXP i.MX 95 (i.MX 95 processor) |
  | 定位 | 設計用於 AI 推論與工業應用；緊湊封裝重新定義功耗與精度 |
  | Phase in | 2026/04 |
  | Longevity (EOL) | 2036/04 |
  
  ## Features
  
  ### High Performance & Energy Efficiency
  1. NXP i.MX95 CPU，六核 Cortex-A55，最高時脈 2.0GHz
  2. 整合型 NPU，適合各種 AI/ML 推論任務
  3. 低功耗高效能，延長裝置運行時間並降低散熱需求
  
  ### Flexible I/O Configuration
  1. 支援 1/2/4/8GB LPDDR4 記憶體與 eMMC 儲存
  2. 可配置多種 I/O：USB、PCIe、MIPI-CSI、GbE、10 GbE
  3. QSM 1.1 Size-L 設計易於系統整合，特別適合空間受限應用
  
  ### Embedded Software & Security
  1. 相容 Yocto、Debian 等，提供開發套件與驅動程式
  2. 整合 NXP eIQ AI 軟體與安全框架，強化資料保護
  3. 附預配置軟體設定與可選開發套件
  
  ### Compact Design and Outdoor Durability
  1. 強固設計：可靠運行於 -40 ~ 85°C（依寬溫 SKU），具抗震與穩定供電
  2. 客製化服務：可選無線模組（如 Wi-Fi/5G）、客製 I/O 介面與韌體客製
  
  ## Applications
  - Robotics / Automation（機器人／自動化）
  - Industrial Diagnostics（工業診斷）
  - Medical Diagnostics（醫療診斷）
  
  ## Materials
  - Product Page（產品頁面 QR Code）
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_08_r79c15 -->
- **slides_and_charts_Arm_Arm_slide_09_r79c28** (Row 79, Col 28, 1185x682): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_09_r79c28.jpg)
    ## AOM-2721 產品關鍵資訊
  
  **基本資訊**
  - 型號：AOM-2721
  - 規格標準：SGeT OSM 1.1 Size-L
  - 處理器：Dragonwing Q6 processor
  - 定位：Unleashing On-Device AI（緊湊封裝、重定義功耗與精度）
  - Phase in：2025/02
  - Longevity：2035/02
  
  **Features**
  
  | 類別 | 規格細節 |
  |---|---|
  | High-Performance Processing | 1. Qualcomm® QCS6490 Kryo™ 670 CPU，八核 ArmV8，最高 2.7GHz；2. On-board LPDDR5 8GB，8533MT/s memory；3. Qualcomm® Hexagon processor，最高 12 Tops；4. Andreo GPU 643 與 Andreo VPU 633 graphics engine |
  | Network and I/O Connectivity | 1. 2 x GbE (Gigabit Ethernet)，1 x USB 3.2 Gen2，2 x PCIe；2. 1 x MIPI-DSI，1 x eDP；3. 支援 Qualcomm WiFi 與 5G 技術（透過可選 M.2 模組） |
  | Developer-friendly Software Ecosystem | 1. 支援 Linux、Windows、Ubuntu OS；2. Advantech EdgeAI SDK 與 Qualcomm® AI Engine Direct SDK；3. Advantech Robotic Suite |
  | Compact Design and Outdoor Durability | 1. 超薄型 OSM 搭配表面貼裝技術組裝，提升空間效率，易整合於受限空間；2. 高抗震設計，可 withstand 戶外嚴苛環境，確保應用可靠連續運行 |
  
  **Applications**
  - Robotics / Automation
  - AMR / Drone
  - HMI / AIO PC
  
  **Materials**
  - Product Page（QR Code）
  - Press Release（QR Code）
  
  **備註**
  - 圖中無替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_09_r79c28 -->
- **slides_and_charts_Arm_Arm_slide_10_r110c1** (Row 110, Col 1, 1192x680): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_10_r110c1.jpg)
    ## SMARC Roadmap（AQM-Nao & Compact）
  
  ### 圖例
  - **狀態**：Available（紅）／Developing（藍）／Planning（灰）
  - **時間標記**：MP Time（紅底）／Kick off Time（灰底）
  - **溫度範圍**：-20~70°C（藍）／-20~80°C（粉）／-40~85°C（紅）
  - 時間軸：2026（New Available）
  
  ### 模組規格總表
  
  | 型號 | 狀態 | SoC / CPU | 核心 / TOPS | SMARC 版本 | OS | 時間標記 |
  |---|---|---|---|---|---|---|
  | AOM-6731 | Developing | Qualcomm X-Elite / Oryon Arm v8 | — | V2.2 | Windows | MP Q1'26 |
  | AOM-6741 | Available | Qualcomm Dragonwing IQ9 / KRYO™ 64 bit SoC | 100 TOPS (Dense) | V2.2 | Linux | MP Q3'26 |
  | AOM-6451 | Planning | Qualcomm Dragonwing IQ10 / KRYO™ 64 bit SoC | 18 cores / 700 TOPS | V2.2 | Linux | Kick off Q2'26 |
  | ROM-5780 | Available | ROCKCHIP RK3399 | Cortex-A72+A53 | V2.0/2.1 | Debian & Android | — |
  | ROM-6881 | Available | ROCKCHIP RK3588 | Cortex-A76 / 6 TOPS | V2.1 | Debian & Android | — |
  | AOM-5721 | Developing | Qualcomm QCS6490/5430 | Arm v8 | V2.2 | Yocto, Windows | MP Q1'26 |
  | ROM-5880 | Available | ROCKCHIP RK3568 | Cortex-A55 | V2.0/2.1 | Debian & Android | — |
  | AOM-5521 | Available | NXP i.MX95 | Cortex-A55 | V2.2 | Yocto | — |
  | AOM-5841 | Developing | Rockchip RK3576 | Cortex-A72+53, 6 TOPS | V2.2 | Debian & Android | MP Q2'26 |
  | AOM-5842 | Planning | Rockchip RK3572 | Cortex-A73+A53, 3 TOPS | V2.2 | Debian & Android | Kick off Q3'26 |
  | AOM-5421 | Planning | MediaTek Genio720/520, 6x cores | Cortex-A78/A55 | V2.2 | Linux, Android | Kick off Q3'26 |
  | ROM-5720 | Available | NXP i.MX 8M | Cortex-A53 | V2.0/2.1 | Yocto | — |
  | ROM-5722 | Available | NXP i.MX 8M Plus | Cortex-A53 | V2.0/2.1 | Yocto | — |
  | ROM-5721 | Available | NXP i.MX 8M Mini | Cortex-A53 | V2.0/2.1 | Yocto | — |
  | ROM-5620 | Available | NXP i.MX 8X | Cortex-A35 | V2.0/2.1 | Yocto & QNX | — |
  | ROM-5420 | Available | NXP i.MX6 | Cortex-A9 | V1.1 | Yocto | — |
  | AOM-5522 | Planning | NXP i.MX937 | Cortex-A55 | V2.2 | Yocto | Kick off Q2'26 |
  | AOM-5523 | Planning | NXP i.MX937 | Cortex-A55 | V2.2 | Yocto | Kick off Q3'26 |
  
  ### 備註
  - 品牌：Advantech（愛普強）；合作圖示含 SMARC 標誌與 Fanless 支援標示。
  - 部分型號 OS 欄標註 *Yocto*（斜體）。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_10_r110c1 -->
- **slides_and_charts_Arm_Arm_slide_11_r111c15** (Row 111, Col 15, 1198x671): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_11_r111c15.jpg)
    # AOM-5721 產品摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | AOM-5721 |
  | 模組標準 | SG&T SMARC 2.2 |
  | 處理器 | Qualcomm Dragonwing Q6 |
  | Phase-in | 2026/02 |
  | Longevity | 2035/02 |
  | 定位 | On-Device AI，適用次世代工業、零售與智慧 IoT 應用 |
  
  ## Features
  
  ### High-Performance Processing
  - Qualcomm QCS6490 Kryo 670 CPU，八核 Armv8，最高 2.7GHz
  - On-board LPDDR5 8GB，8533MT/s 記憶體
  - Qualcomm Hexagon 處理器，最高 12 Tops
  - Andreo GPU 643 與 Andreo VPU 633 圖形引擎
  
  ### Network and I/O Connectivity
  - 2 x GbE (Gigabit Ethernet)、1 x USB 3.2 Gen2、2 x PCIe
  - 支援多顯示介面，適用沉浸式應用
  - 進階相機處理與 4K 影片編碼
  - 企業級 Wi-Fi 6E、5G（透過可選 M.2 模組）
  
  ### AI-Driven Intelligence & Multi-OS Flexibility
  - 支援 Linux、Windows、Ubuntu OS
  - Advantech EdgeAI SDK 與 Qualcomm AI Engine Direct SDK
  - AI 加速器架構支援裝置端機器學習（影像辨識、自主導航、即時分析）
  
  ### Robust Security & System Integrity
  - Secure boot、硬體加密、可信執行環境（TEE）保護關鍵資料
  - 硬體與軟體雙層安全防護，確保任務關鍵操作穩定
  
  ## Applications
  - Robotics / Automation
  - Self-Service KIOSK
  - Lab Instruments
  
  ## Materials
  - Product Page（含 QR Code）
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_11_r111c15 -->
- **slides_and_charts_Arm_Arm_slide_12_r112c28** (Row 112, Col 28, 1203x664): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_12_r112c28.jpg)
    ## AWM-5521 產品摘要
  
  **產品定位**：Next-gen Edge Computing 模組（高效能處理、強固安全、進階多媒體，緊湊省電）
  
  | 項目 | 內容 |
  |---|---|
  | 型號 | AWM-5521 |
  | 處理器 | NXP i.MX 95 |
  | 標準 | SGeT SMARC 2.2 |
  | Phase in | 2025/04 |
  | Longevity | 2035/04 |
  
  ### Features
  
  **High Performance & Energy Efficiency**
  1. NXP i.MX95 CPU，6 核 Cortex-A55，最高 2.0GHz
  2. 整合 NPU，適合各類 AI/ML 推論任務
  3. Energy Flex Architecture：低功耗下提供高效能，延長作業時間並降低熱需求
  
  **Advanced Graphics & Connectivity**
  1. 支援 4K60 影片處理與多螢幕輸出（多媒體應用）
  2. 廣泛週邊支援：PCIe、USB 3.0、高速 Ethernet、多種記憶體介面
  3. 可配置多重 I/O：GPIO、CAN、UART、I2C、SPI
  
  **Embedded Software & Security**
  1. 相容 Yocto、Debian 等，提供開發套件與驅動程式
  2. 整合 NXP eIQ AI 軟體與安全框架，強化資料保護
  3. 整合 EdgeLock® Secure Enclave 與進階加密服務
  
  **Flexible Integration & Ecosystem Support**
  1. 豐富週邊生態系：完整介面與連線選項，支援多元工業與智慧應用
  2. 客製化服務：可選無線模組（Wi-Fi/5G）、客製 I/O 介面、韌體客製
  
  ### Applications
  - Building Automation（樓宇自動化）
  - AI Vision & Surveillance（AI 視覺與監控）
  - Patient Monitor（病人監視器）
  
  ### Materials
  - Product Page（見 QR Code）
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_12_r112c28 -->
- **slides_and_charts_Arm_Arm_slide_13_r140c1** (Row 140, Col 1, 1194x665): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_13_r140c1.jpg)
    # Carrier Board Matrix
  
  ## SMARC
  
  | Carrier Board | 規格 | 支援 Module | 晶片 |
  |---|---|---|---|
  | AOM-DB6500 | SMARC 2.2 (Proprietary) | AOM-6741 | Qualcomm IQ-9 |
  | AOM-DB6700 | SMARC 2.2 | AOM-5721 / AOM-6731 | Qualcomm QSC6409 / Qualcomm IQ-X |
  | SOM-DB2510 | SMARC 2.0/2.1.1 | ROM-5722 / AOM-5521 | NXP i.MX8M Plus / NXP i.MX95 |
  | ROM-DB5901 | SMARC 2.0 | ROM-5620 / ROM-5720 / ROM-5721 | NXP i.MX8X / NXP i.MX8M / NXP i.MX8M Mini |
  | ROM-DB5900 | SMARC 1.1 | ROM-5420 B1 | NXP i.MX6 |
  
  ## OSM
  
  | Carrier Board | 規格 | 支援 Module | 晶片 |
  |---|---|---|---|
  | AOM-DK2521 | OSM 1.2 Development Kit | AOM-2521 | NXP i.MX95 |
  | AOM-DK2721 | OSM 1.1 Development Kit | AOM-2721 | Qualcomm QSC6409 |
  | ROM-DK2820 | OSM 1.1 Development Kit | ROM-2820 | NXP i.MX93 |
  | ROM-DK2620 | OSM 1.1 Development Kit | ROM-2620 | NXP i.MX8 ULP |
  
  ## 備註
  - 圖表僅含 Formfactor / Carrier Board / Module Supported 三欄對應關係，無 MP/EOL/Phase-in 日期、價格或百分比趨勢資訊。
  - 晶片供應商彙整：Qualcomm（IQ-9、IQ-X、QSC6409）、NXP（i.MX95、i.MX8M Plus、i.MX8X、i.MX8M、i.MX8M Mini、i.MX6、i.MX93、i.MX8 ULP）。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_13_r140c1 -->
- **slides_and_charts_Arm_Arm_slide_14_r141c15** (Row 141, Col 15, 1189x654): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_14_r141c15.jpg)
    # Carrier Board Matrix
  
  | Formfactor | Carrier Board | 規格版本 | Module Supported | 模組規格 |
  |---|---|---|---|---|
  | Qseven | ROM-7720WO | Qseven 2.1 | ROM-7720 | NXP i.MX6 |
  | Qseven | ROM-DB7502 | Qseven 2.0/2.1 | ROM-7510 | TI Sitara AM5728 |
  | Qseven | ROM-DB7501 | Qseven 2.0 | ROM-7421 | NXP i.MX6 |
  | Qseven | ROM-DB7500 | Qseven 1.2 | ROM-7420 | NXP i.MX6 |
  | RTX | ROM-DB3900 (SWA2E) | RTX 2.1 | ROM-3620 | NXP i.MX8 |
  | RTX | ROM-DB3900 (SWA1E) | RTX 2.0 | ROM-3420 | NXP i.MX6 |
  | COMe | SOM-DB5920 | COMe 3.0 | ROM-8720 | NXP LS1046A |
  
  ## 重點摘要
  - **Formfactor 分類**：Qseven（4 組）、RTX（2 組）、COMe（1 組）
  - **Carrier Board 型號**：ROM-7720WO、ROM-DB7502、ROM-DB7501、ROM-DB7500、ROM-DB3900 (SWA2E)、ROM-DB3900 (SWA1E)、SOM-DB5920
  - **Module 型號**：ROM-7720、ROM-7510、ROM-7421、ROM-7420、ROM-3620、ROM-3420、ROM-8720
  - **處理器平台**：NXP i.MX6（ROM-7720/7421/7420/3420）、TI Sitara AM5728（ROM-7510）、NXP i.MX8（ROM-3620）、NXP LS1046A（ROM-8720）
  - **特殊備註**：ROM-DB3900 依 SWA2E/SWA1E 區分 RTX 2.1/2.0 版本，分別對應 ROM-3620 (i.MX8) 與 ROM-3420 (i.MX6)
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_14_r141c15 -->
- **slides_and_charts_Arm_Arm_slide_15_r170c15** (Row 170, Col 15, 1736x988): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_15_r170c15.jpg)
    # EPC-R7300 產品重點摘要（研華 Advantech）
  
  ## 產品定位
  - **型號**：EPC-R7300
  - **標語**：From Development to Production — The Industrial PC Solution Powered by NVIDIA Jetson Orin Nano/NX
  - **支援 AI 模型**：LLMs、VLMs、ViTs
  
  ## 關鍵日期
  | 項目 | 時間 |
  |---|---|
  | Phase In（導入） | 2023, Q3 |
  | Longevity（長期供貨） | 2032, Jan. |
  
  ## 核心規格與特色
  
  ### 高效能 AI 邊緣運算
  - 搭载 **NVIDIA Jetson Orin Nano/NX**，針對 AI 推理最佳化
  - 整合 **Phison aiDAPTIV** 技術，提升 AI 模型執行效率
  - 支援 **LLMs、VLMs、ViTs** 進階 AI 工作負載
  
  ### 緊湊模組化設計
  - 低輪廓機箱尺寸：**173 × 152 × 55 mm**
  - **模組化擴充插槽**，可依工作負載客製
  - 最佳化**散熱管理**，維持高效能輸出
  
  ### 豐富 I/O 與擴充選項
  - **M.2 插槽**：NVMe 儲存與無線連線（Key M、Key E、Key B）
  - 多樣後方 I/O：**GPIO、RS-232/422/485、4x GbE**
  - 針對 **AIoT、工業自動化、機器人**最佳化連線
  
  ### 強固工業設計（嚴苛環境）
  - 工作溫度範圍：**-20 ~ 70°C**
  - 寬電壓輸入：**9 ~ 24V**
  - 抗震能力：最高 **3.0 Grms**
  
  ### 應用導向軟體整合
  - **Advantech DeviceOn**：遠端邊緣設備監控與 AI 生命週期管理
  - **ROS2 & EdgeAI SDK**：適合機器人控制與機器視覺應用
  - 長期 **JetPack OS** 支援，定期提供安全與功能更新
  
  ## 機身後方接口（由左至右）
  - HDMI
  - LAN1、LAN2
  - USB
  - DC-IN 9-36V（端子檜供電）
  
  ## 品牌
  - **Advantech（研華）**
  
  > 備註：本簡報未提供價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_15_r170c15 -->
- **slides_and_charts_Arm_Arm_slide_16_r171c1** (Row 171, Col 1, 1190x672): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_16_r171c1.jpg)
    # Edge System Roadmap（Advantech）
  
  ## 圖例與狀態
  - **狀態**：Available（紅）／Developing（藍）／Planning（灰）
  - **MP Time**（紅標）／**Kick off Time**（灰標）
  - **溫度範圍**：-20~70°C（藍）／-20~80°C（粉）／-40~85°C（紅）
  - **Fanless** 設計圖示
  - **時間軸**：New Available → 2026
  
  ## 產品型號規格
  
  | 型號 | 狀態 | 處理器 / CPU | AI 算力 | I/O 與介面 | OS |
  |---|---|---|---|---|---|
  | **EPC-R7200** | Available | NVIDIA Nano/ TX2 NX / XAVIER NX；Arm v8 | up to 21 TOPS AI | UIO40-Express I/O | Ubuntu / Jetpack |
  | **EPC-R7300** | Available | NVIDIA Orin Nano/ Orin NX；Arm v8 | up to 157 TOPS AI | UIO40-Express I/O | Ubuntu / Jetpack |
  | **EPC-R7400** | Planning（Q4'26） | NVIDIA ORIN2 | 2X Perf.、Save 40% power（compared with Nano1） | UIO40-Express I/O | Ubuntu / Jetpack |
  | **EPC-R4680** | Available | ROCKCHIP RK3288；Arm Cortex-A17 | — | 4K HDMI/ 5 USB/ 6 RS-232 | Debian & Android |
  | **EPC-R4710** | Available | ROCKCHIP RK3399；Arm Cortex-A72+A53 | — | 2 HDMI/ USB 3.0 / 2 GbE | Debian & Android |
  | **EPC-R5710** | Available | NXP i.MX8M Plus；Arm Cortex A53 | 2 TOPS AI | UIO40-Express | Yocto Linux |
  | **EPC-R3710** | Available | ROCKCHIP RK3399；Arm Cortex-A72+A53 | — | UIO40-Express I/O | Debian & Android |
  | **EPC-R3720** | Available | NXP i.MX8M Plus；Arm Cortex A53 | 2 TOPS AI | UIO40-Express I/O | Yocto Linux |
  | **EPC-R3220** | Available | Ti AM3352；Arm Cortex-A8 | — | 2x RS-485, 2x GbE, 8x GPIO | Yocto Linux |
  | **EPC-R3430** | Available | NXP i.MX6；Arm Cortex-A9 | — | Max. 2 GbE, 6 USB | Yocto Linux |
  
  ## 備註
  - 唯一 Planning 型號為 **EPC-R7400**，目標時間 **Q4'26**。
  - 其餘型號皆為 **Available** 狀態。
  - 廠牌：**ADVANTECH**。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_16_r171c1 -->
- **slides_and_charts_Arm_Arm_slide_17_r206c1** (Row 206, Col 1, 1737x967): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_17_r206c1.jpg)
    # Free Your Team from BSP Maintenance - BSP Launcher
  
  **副標：** Build Faster. Maintain Smarter. Upgrade Continuously.
  
  ## 核心功能（編號 1-4）
  
  | # | 功能 | 說明 |
  |---|------|------|
  | 1 | BSP Launcher UI | Web/Desktop 介面，用於操作與功能選擇 |
  | 2 | Command Dispatcher | 將 UI 指令路由至適當的功能模組 |
  | 3 | BSP Modularization | 支援跨 Yocto、Debian、Ubuntu 的模組化 |
  | 4 | Functional Modules | 多樣化模組，用於刷寫、建置與管理 BSP |
  
  **整合主軸：** Unified BSP Management（統一 BSP 管理）
  
  ## 介面截圖資訊
  
  - **標題標籤：** BSP Launcher on the NXP i.MX95-based Platform
  - **操作步驟：**
    - STEP 01：ACTION SELECTION（動作選擇）
    - STEP 02：ENVIRONMENT SETUP（環境設定）
    - STEP 03：DOWNLOAD RESOURCES（下載資源）
    - STEP 04：FLASH ON DEVICE（刷寫至裝置）
  - **動作選項：** Flash on Device、Build BSP
  - **合作品牌浮標：** KAPWING
  
  ## Platform Support List（平台支援清單）
  
  | 晶片商 | 支援型號 |
  |--------|----------|
  | NVIDIA | Jetson Series |
  | NXP | i.MX 8MP、i.MX 93、i.MX 8ULP、i.MX 95 |
  | Qualcomm | QCS6490 |
  | Rockchip | RK3568 |
  
  ## 廠商
  
  - ADVANTECH（研華）
  
  > 註：本簡報未含價格、百分比趨勢、MP/EOL/Phase-in 日期、替代型號與組織人名欄位。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_17_r206c1 -->
- **slides_and_charts_Arm_Arm_slide_18_r206c14** (Row 206, Col 14, 1770x980): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/Arm/Arm_slide_18_r206c14.jpg)
    # AIM-Linux Community 關鍵資訊
  
  ## 平台定位
  - **名稱**：AIM-Linux Community（Advantech）
  - **網址**：`forum.aim-linux.advantech.com`
  - **描述**：An online community where Advantech, customers and partners collaborate, co-create, share and learn
  - **加入方式**：Scan to Join Now（QR Code）
  
  ## 三大功能主軸
  | 功能 | 說明 |
  |---|---|
  | Share Arm-based Technologies | 分享 Arm 架構技術 |
  | Interact with Embedded Experts | 與嵌入式專家互動 |
  | Online Store & Customer Service | 線上商店與客戶服務 |
  
  ## 支援作業系統品牌（圖示方塊）
  - Debian
  - Android
  - Yocto Project
  - Ubuntu
  
  ## 論壇分類結構（Categories）
  | 分類 | Topics 數 | 子標籤 |
  |---|---|---|
  | News & Announcements | 19 | Product、Use Cases、Events、Trending in Tech |
  | AIM-Linux Software Release & Update | 38 | BSP & Image Release、Patch Update、Knowledge Base、Roadmap |
  | Windows on Arm | 8 | Technical Support |
  | Supports | — | — |
  
  ## 論壇最新帖子（Latest，含型號/規格）
  | 標題 | 回覆/人氣 | 標籤 |
  |---|---|---|
  | [OS Image Release VD0018] Yocto 4.2 on RSB-3430 with NXP i.MX 6 DualQuad | 0 / 20h | BSP & Image Release, imx, rob-3430 |
  | [OS Image Release VD0051] Yocto 4.2 on ROM-2620 with NXP i.MX8 ULP | 0 / 20h | BSP & Image Release, arm, imx8ulp |
  | RSB-3720 Win10 BSP Inquiry | 6 / 5d | Windows on Arm, rob-3720 |
  | [New Product] Advantech Releases R... 5" Pico-ITX with M... emio 1200 for Vision-... | 0 / 27d | （部分文字被遮擋） |
  
  ## 備註
  - 本投影片未含 MP/EOL/Phase-in 日期、價格或百分比趨勢、替代型號對照、組織人名等資訊。
  - 部分帖子標題與標籤因畫面遮擋/模糊無法完整判讀（已標註「...」）。
  <!-- VLM_DETAIL:slides_and_charts_Arm_Arm_slide_18_r206c14 -->

### Sheet: ASR (8 slides)
- **slides_and_charts_ASR_ASR_slide_01_r15c1** (Row 15, Col 1, 1901x1061): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_01_r15c1.jpg)
    # Robot Board Product Roadmap (Advantech)
  
  ## 圖例
  - **狀態色**：紅 = Available｜藍 = Developing｜灰 = Planning
  - **時間標記**：紅色膠囊 = MP Time｜灰色膠囊 = Kick off Time
  - **時間軸**：New Available → 2026
  
  ## 產品分類軸（由上而下）
  Robotic Suite / Humanoid / Cobot-Special Vehicle / AMR-Robot Arm
  
  ---
  
  ## Robotic Suite
  
  | 產品 | 狀態 | 時間 | 關鍵資訊 |
  |---|---|---|---|
  | Robotic Suite 1.1 | Available | — | Scalable solution：Intel、Qualcomm、Nvidia；Perception、SLAM、Navigation、auto pilot、communication、AI |
  | Robotic Suite 2.0 | Developing | MP Time: Q1'26 | Add AMR/Drone&robot arm solution；Add-on DFSI partner management and control；Add-on Autoware Algorithm |
  
  ## Humanoid
  
  | 型號 | 狀態 | 時間 | 規格 |
  |---|---|---|---|
  | ASR-A702 | Developing | MP Time: April'26 | Dynamic Path；6x GbE, 6x USB, CANBus, 8x GMSL；Nvidia AGX Thor；2070 TFLOPS；Mini ITX 170 x 170 mm |
  | ASR-A901 | Planning | Kick off: Q1'26 | Dynamic Path；4x GbE, 6x USB, CANBus, 8x GMSL；Intel Core Ultra + Nvidia Jetson；Up to 2070 TFLOPS；230 x 165 mm |
  | ASR-A703 | Planning | Kick off: Q2'26 | Dynamic Path；6x GbE, 6x USB, CANBus, 8x GMSL；Qualcomm IQ10；350 TOPS/700 SPARES；Mini ITX 170 x 170 mm |
  
  ## Cobot / Special Vehicle
  
  | 型號 | 狀態 | 時間 | 規格 |
  |---|---|---|---|
  | ASR-A701 | Available | — | Dynamic Path；4x GbE, 4x USB, CANBus, 8x GMSL；Nvidia AGX Orin/Orin NX；Up to 275 TOPS；170 x 170 mm (miniITX) |
  | ASR-A503 | Developing | MP Time: July'26 | Dynamic Path；4x GbE, 4x USB, CANBus, 8x GMSL；Qualcomm QCS9075M；100 TOPS；165 x 115 mm (4") |
  | ASR-A504 | Planning | Kick off: Q1'26 | Fleet Collaboration；4x GbE, 2x USB, CANBus, 4x GMSL；Intel Panther Lake；180TOPs；165 x 115 mm (4") |
  
  ## AMR / Robot Arm
  
  | 型號 | 狀態 | 時間 | 規格 |
  |---|---|---|---|
  | ASR-A501 | Available | — | Fleet Collaboration；4x GbE, 4x USB, CANBus, 4x GMSL；Rockchip RK3588；6 TOPS；165 x 115 mm (4") |
  | ASR-A502 | Available | — | Fleet Collaboration；3x GbE, 4x USB, CANBus, 4x GMSL；Intel Arrow Lake；96TOPS；146 x 102 mm (3.5") |
  
  ---
  
  ## 備註
  - 圖中未出現價格/百分比趨勢、替代型號、組織人名等欄位。
  - 時間標記僅標於部分產品（MP Time / Kick off Time），Available 產品未標日期。
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_01_r15c1 -->
- **slides_and_charts_ASR_ASR_slide_02_r15c14** (Row 15, Col 14, 1905x1065): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_02_r15c14.jpg)
    # Robot System Product Roadmap (Advantech)
  
  ## 圖例
  - **狀態**：Available(紅) / Developing(藍) / Planning(灰)
  - **時間標記**：MP Time(紅橢圓) / Kick off Time(灰橢圓)
  - **時間軸**：New Available → 2026
  
  ## Cobot / Special Vehicle
  
  | 型號 | 狀態 | 時間點 | 軟體/功能 | 介面 | 處理器/平台 | 算力 | 尺寸 (mm) |
  |---|---|---|---|---|---|---|---|
  | AFE-R750 | Available | New Available | Dynamic Path | 4x GbE, 4x USB, CANBus, 4x/8x GMSL | Nvidia Orin NX/AGX Orin | Up to 275 TOPS | 177 x 174 x 60/80 |
  | AFE-A702 | Developing | MP Time: April '26 | Dynamic Path | 6x GbE, 6x USB, CANBus, 8x GMSL | Nvidia AGX Thor | Up to 2070 TFLOPS | 177 x 174 x 85 |
  | AFE-A503 | Developing | MP Time: July '26 | Dynamic Path | 4x GbE, 4x USB, CANBus, 8x GMSL | Qualcomm QCS9075M | 100 TOPS | 175 x 119 x 80 |
  | AFE-A504 | Planning | Kick off Time: Q1' 26 | Dynamic Path | 4x GbE, 6x USB, CANBus, 4x GMSL | Intel Panther Lake | 180 TOPs | 165 x 115 (4") |
  
  ## AMR / Robot Arm / Forklift
  
  | 型號 | 狀態 | 時間點 | 軟體/功能 | 介面 | 處理器/平台 | 算力 | 尺寸 (mm) |
  |---|---|---|---|---|---|---|---|
  | AFE-R770 | Available | New Available | Fleet Collaboration | 4x GbE, 4x USB, CANBus, Ignition | Intel 14th gen core i | Up to 52 TOPS | 200 x 215 x 55 |
  | AFE-R760 | Available | New Available | Fleet Collaboration | 3x GbE, 4x USB, CANFD, 4x GMSL | Intel Core Ultra | Up to 96 TOPS | 170 x 130 x 60 |
  | AFE-R761 | Available | New Available | Fleet Collaboration | 4x GbE, 4x USB, CANBus, 4x GMSL | Rockchip RK3588 | 6 TOPS | 175 x 150 x 57 |
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_02_r15c14 -->
- **slides_and_charts_ASR_ASR_slide_03_r56c1** (Row 56, Col 1, 1901x1073): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_03_r56c1.jpg)
    # Drone Module Product Roadmap (Advantech)
  
  ## 圖例
  - **狀態**：Available(紅) / Developing(藍) / Planning(灰)
  - **時間標記**：MP Time(紅) / Kick off Time(灰)
  - **時間軸**：2026 → 2027
  
  ## 產品分類座軸
  - **FC + Companion Computer**：SMARC、Board
  - **Companion Computer**：Board、OSM
  
  ## 產品時程與規格
  
  | 型號 | 分類 | 狀態 | 時間點 | 應用 | 處理器 | 效能 | 介面 | 尺寸/規格 |
  |---|---|---|---|---|---|---|---|---|
  | **AOM-2721** | Companion Computer / OSM | Available(紅) | 2026(已上市) | Remote Control | Qualcomm QCS6490, 8x cores | 12 TOPS (Intel Core i Level) | — | OSM Size L (45 x 45 mm) |
  | **ASR-D501** | Companion Computer / Board | Developing(藍) | Aug'26 (MP Time) | Remote Control | Qualcomm QCS6490 | 12 TOPS | 2x GbE, 2x USB, CANBus, 4x MIPI | 100 x 60 mm |
  | **AOM-6741** | FC + Companion Computer / SMARC | Developing(藍) | Q3'26 (MP Time) | Auto-Pilot | Qualcomm IQ9 / KRYO™ 64 bit SoC | 100 TOPS (Dense) | — | SMARC V2.2 |
  | **ASR-D701** | FC + Companion Computer / Board | Planning(灰) | Q2'26 (Kick off Time) | Auto-Pilot | Qualcomm IQ9 | 100 TOPS | 2x GbE, 3x USB, CANBus, 8x MIPI | 146 x 102 mm |
  
  ## 備註
  - 時程順序依圖上標註：ASR-D701 為 Planning 階段，Kick off Time 標 Q2'26；AOM-6741 MP Time Q3'26；ASR-D501 MP Time Aug'26；AOM-2721 已 Available。
  - 無替代型號、價格或百分比趨勢資訊於本圖中。
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_03_r56c1 -->
- **slides_and_charts_ASR_ASR_slide_04_r56c17** (Row 56, Col 17, 1894x1056): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_04_r56c17.jpg)
    # Comprehensive Robotic Focusing Strategy（機器人綜合聚焦策略）
  
  ## 產品套件
  - **Robotic Suite**
  
  ## 應用產品線（右側分類）
  | 應用類別 | 對應硬體示意 |
  |---|---|
  | AMR（自主移動機器人） | 主機板 / 嵌入式模組 |
  | Humanoid（人形機器人） | 嵌入式模組 / 主機板 |
  | Robot Arm（機械手臂） | 嵌入式電腦 / 工業級主機 |
  
  ## 技術能力模組（左側圖示列舉）
  - **Sensor Node**（感測節點）
  - **Sensing Perception**（感測感知）
  - **Visual Perception**（視覺感知）
  - **Industrial Protocol**（工業通訊協定）
  - **AI Accelerate SDK**（AI 加速軟體開發套件）
  - **SLAM & Map Data**（SLAM 與地圖資料）
  - **Path Planning**（路徑規劃）
  - **Navigation & Localization**（導航與定位）
  
  ## 底部硬體類別
  | 類別 | 說明 |
  |---|---|
  | Industrial Sensors | 工業感測器（含深度相機、光達、感測模組等） |
  | Wireless Module | 無線模組 |
  | Industrial Display | 工業顯示器 |
  
  ## 合作／支援晶片平台
  - **NVIDIA**
  - **Intel**
  - **Qualcomm**
  
  > 備註：此圖為產品策略總覽，未含具體產品型號、規格數字、MP/EOL/Phase-in 日期、價格趨勢或組織人名。
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_04_r56c17 -->
- **slides_and_charts_ASR_ASR_slide_05_r100c1** (Row 100, Col 1, 1890x1055): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_05_r100c1.jpg)
    # Starting Industrial Drone Business Development
  
  ## 市場數據
  - **CAGR**：20.8%
  - **市場規模**：USD 95.4 Billion by 2034
  
  ## 應用領域
  - Delivery（配送）
  - Public Safety（公共安全）
  - Agriculture（農業）
  - Inspection（巡檢）
  
  ## 市場痛點／機會
  - Lack of reliable industrial-grade solutions（缺乏可靠的工業級解決方案）
  - Rising demand for non-China supply chains（非中國供應鏈需求上升）
  - No unified hardware and software architecture（缺乏統一的硬體與軟體架構）
  
  > 註：本簡報未包含產品型號、MP/EOL/Phase-in 日期、價格趨勢、替代型號與組織人名等資訊。
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_05_r100c1 -->
- **slides_and_charts_ASR_ASR_slide_06_r100c14** (Row 100, Col 14, 1891x1064): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_06_r100c14.jpg)
    # Driving Drone Innovation with Scalable Control Solutions
  
  ## 產品應用分類與對應模組
  
  | 應用場景 | 子類別 / 模組 |
  |---|---|
  | **Handheld Controller**（手持控制器） | Control Module；Video Transmission |
  | **Ground Control Station**（地面控制站） | Control Module；Communication；Video Transmission |
  | **Flight Controller + Companion Computer**（飛控＋伴侶電腦） | Flight Controller + Companion Computer |
  | **Companion Computer Only**（僅伴侶電腦） | Companion Computer Only；Sensor |
  | **Separate Gimbal**（獨立雲台） | Camera Control Module；IMU；Camera |
  
  ## 關鍵資訊備註
  - 圖中未提供具體產品型號、規格數字、MP/EOL/Phase-in 日期、價格或百分比趨勢。
  - 圖中未出現替代型號對照或組織人名。
  - 可見品牌標記：IMU 模組標示 **Xsens**；Ground Control Station 螢幕介面標示 **AeroBot** 字樣。
  - 分類邏輯：依無人機控制鏈路劃分五大方案（手持控制器、地面站、飛控＋伴侶電腦、僅伴侶電腦、獨立雲台），各方案下掛載對應硬體模組（控制模組、視訊傳輸、通訊、感測器、IMU、相機等）。
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_06_r100c14 -->
- **slides_and_charts_ASR_ASR_slide_07_r143c1** (Row 143, Col 1, 1895x1068): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_07_r143c1.jpg)
    # ASR-D501 產品重點摘要
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品類別 | Drone Controller（無人機專用控制板） |
  | 型號 | ASR-D501 |
  | 主晶片 | Qualcomm QCS6490 |
  | 定位 | Dedicated Control Board for Drone Application；AI-Native, MIPI Camera |
  | 軟體/生態 | Robotic Suite、Qualcomm、Ubuntu |
  | 認證 | CE、FCC |
  | 品牌 | ADVANTECH |
  | Phase In | April 2026 |
  | Longevity | 2038 |
  
  ## Features
  
  **運算與 AI 效能（低功耗）**
  - Qualcomm QCS6490 Kryo 8 Cores，最高 2.7GHz
  - 內建 12Tops AI 加速器
  - 支援 AI streaming、visual SLAM、Gimbal
  
  **無人機專用 I/O**
  - 1x GbE（GH connector）& 2x USB3.0（Type C），供 LiDAR 與深度相機等
  - 3x UART、1x I2C、8x GPIO（GH connector），供多感測器
  - 2x CAN FD，連接飛控
  - M.2 擴充槽，供 LTE/5G/GPS 模組
  
  **低延遲可見光相機嵌入式**
  - 5x MIPI-CSI，可堆疊相機介面感測模組
  
  **AMR 專用設計**
  - 無風扇散熱設計
  - DC 輸入支援 5~12V（電池連接）
  - 工作溫度 -20 ~ 60°C
  
  ## Applications
  - Delivery（配送）
  - Smart Agriculture（智慧農業）
  - Inspection（巡檢）
  
  ## 其他
  - Materials：提供 Top / Bottom 視角圖與側面介面圖
  - Landing Page：簡報內附 QR Code 連結
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_07_r143c1 -->
- **slides_and_charts_ASR_ASR_slide_08_r144c19** (Row 144, Col 19, 1908x1068): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/ASR/ASR_slide_08_r144c19.jpg)
    # AS&R 模組化產品：環境複雜度分類 (Environment Complexity Classification)
  
  **座標軸定義**
  - **X 軸 (Environment Complexity)**：Structured（結構化）→ Rugged（強固/戶外）
  - **Y 軸 (Perception Capability)**：Detection（偵測）→ Recognition（識別）
  
  ---
  
  ## 產品組合分類
  
  | 分類場景 | 感測器組合 | 能力標籤 (Capability) |
  |---|---|---|
  | **Indoor**（室內，低複雜度） | 2D Lidar、9-axis IMU | SLAM、Mapping and Localization |
  | **Indoor & AI Vision Support**（室內 + AI 視覺支援） | 2D Lidar、2D Camera (GMSL)、9-axis IMU | SLAM、Object Recognition、Mapping and Localization |
  | **Complex Scene & High AI Vision requirement**（複雜場景 + 高 AI 視覺需求） | 3D Camera (GMSL) | VSLAM、Scene Recognition、Mapping and Localization |
  | **Outdoor & Detection**（戶外 + 偵測） | 3D LiDAR、9-axis IMU | SLAM、Object Detection、Mapping and Localization |
  | **Outdoor & AI Vision Support**（戶外 + AI 視覺支援） | 3D LiDAR、2D Camera (GMSL)、9-axis IMU | SLAM、Object Recognition、Mapping and Localization |
  | **Outdoor & High AI Vision solution**（戶外 + 高 AI 視覺方案） | 3D LiDAR、Stereo Camera (GMSL) | VSLAM、Scene Recognition、Mapping and Localization |
  
  ---
  
  ## 感測器元件清單
  - **2D Lidar**
  - **3D LiDAR**
  - **2D Camera (GMSL)**
  - **3D Camera (GMSL)**
  - **Stereo Camera (GMSL)**
  - **9-axis IMU**
  
  ## 能力/演算法標籤清單
  - **SLAM**（室內/戶外基礎定位建圖）
  - **VSLAM**（視覺 SLAM，用於高 AI 視覺需求）
  - **Object Detection**（物體偵測）
  - **Object Recognition**（物體識別）
  - **Scene Recognition**（場景識別）
  - **Mapping and Localization**（建圖與定位，所有組合皆含）
  
  ## 分類邏輯備註
  - **AI 視覺能力遞進**：Detection → Object Detection → Object Recognition → Scene Recognition（對應 Y 軸由下而上）。
  - **視覺方案差異**：高 AI 視覺需求使用 **3D Camera / Stereo Camera (GMSL)** 並採用 **VSLAM**；AI 視覺支援則使用 **2D Camera (GMSL)** 並採用 **SLAM**。
  - **環境差異**：Indoor 組合以 **2D Lidar** 為主；Outdoor 組合以 **3D LiDAR** 為主。
  - 品牌：**ADVANTECH**。
  
  > 註：本圖未提供產品型號編號、MP/EOL/Phase-in 日期、價格或百分比趨勢、替代型號與組織人名等資訊。
  <!-- VLM_DETAIL:slides_and_charts_ASR_ASR_slide_08_r144c19 -->

### Sheet: EI (12 slides)
- **slides_and_charts_EI_EI_slide_01_r19c1** (Row 19, Col 1, 1838x1032): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_01_r19c1.png)
    # AIR Series Product Roadmap
  
  ## 圖例
  - **狀態**：🟥 Available｜🟦 Developing｜⬜ Planning
  - **時間標記**：🔴 MP Time｜Kick-off Time
  - **溫度**：🟦 0~40/45°C｜🟪 0~50/55°C｜🟥 -20~60°C
  - **符號**：Fanless｜AI+
  
  ---
  
  ## Edge AI HPC
  
  | 型號 | 狀態 | 關鍵規格 | 溫度 | MP/時間 |
  |---|---|---|---|---|
  | AIR-510 (4U) | Available | Intel 12/13/14th Socket, DDR5; PCIe x16, 2x PCIe x4, M.2; 2x GbE, 8x USB3, 6x COM; 850W PSU | 0~40°C | — |
  | AIR-520 (4U) | Available | AMD EPYC 7003 Socket; 4x PCIe x16, M.2; 2x10GbE, 2xGbE, 4xUSB3; 1200W PSU | 0~40°C | — |
  | AIR-540 (4U) | Developing | AMD EPYC 8004 Socket; 6x PCIe x16, 3x M.2; 2x 10GbE, 2x GbE, 4x USB3; 2400W Redundant | 0~40°C | Nov'26 |
  | AIR-541 | Planning | AMD EPYC 9005 Socket; 4x PCIe x16, 3x M.2; 2x 10GbE, 2x GbE, 4x USB3; 2400W, Redundant | 0~40°C | TBD |
  | AIR-410 | Available | AMD Ryzen 8000 CPU, 39 TOPS; PCIe x16, 3x M.2; 3x GbE, 4x USB3, 4x COM; 850W PSU | 0~45°C | — |
  | AIR-420 | Available | AMD Ryzen 7000/9000 CPU; 2x PCIe x16, 2x PCIe x4, 2x M.2; 10GbE, 2x GbE, 5x USB3; 2000W, Redundant | 0~40°C | — |
  | AIR-411 | Developing (AI+) | Intel Bartlett Lake S Socket, DDR5; PCIe x16, 2x M.2; 2x GbE, 4x USB3; 850W PSU | 0~45°C | Oct'26 |
  | AIR-427A | Developing (AI+) | NV Thor IGX T7000, 2070 TFLOPS(FP4); 2x PCIex16, M.2; 2x GbE, 2x QSFP28, 4x USB3 | 0~50°C | POC |
  | AIR-421 | Planning | Intel Nova Lake E/S Socket; PCIex16, 2x M.2; 10GbE, 2x GbE, 4x USB3; 2000W, Redundant | 0~40°C | Q4'26 |
  
  ---
  
  ## AI Appliance
  
  | 型號 | 狀態 | 關鍵規格 | 溫度 | MP/時間 |
  |---|---|---|---|---|
  | AIR-310 | Available | Intel 12/13/14th Desktop CPU; MXM Type A, 2x M.2; 3x GbE, 4x USB3, 4x COM; 12-24 VDC | 0~50°C | — |
  | AIR-355 | Developing (AI+, Fanless) | Intel Panther Lake CPU, 180 TOPS; HDMI, DP, Type-C ALT, 2x M.2, MXM; 4x 2.5GbE, 7x USB3, 1x USB2; 12-24 VDC | -10~50°C | Dec'26 |
  | AIR-120 | Available (AI+, Fanless) | Intel ADL-N/ASL CPU, Hailo8 26TOPS; 3x M.2; 2x GbE, 4x USB, 2x COM; 12-24 VDC | -20~60°C | — |
  | AIR-150 | Available (AI+, Fanless) | Intel 13th 15W CPU, Hailo8 26 TOPS; 3x M.2; 2x GbE, 3x USB 3, 2x CAN; 12-24 VDC | -20~60°C | — |
  | AIR-151 | Developing (AI+, Fanless) | Intel Wildcat Lake, 40 TOPS, DDR5; HDMI, Type-C ALT, 3x M.2; 2x 2.5GbE, 4x USB3, 4x COM; 12-24 VDC | -20~50°C | Mar'27 |
  | AIR-356 | Planning (AI+) | AMD X100 CPU; HDMI, Type-C ALT, 3x M.2; 10 GbE, 2x GbE, 2x USB4, 4x USB3; 12-24 VDC | 0~50°C | Q4'26 |
  
  ---
  
  ## AI Gateway
  
  | 型號 | 狀態 | 關鍵規格 | 溫度 | MP/時間 |
  |---|---|---|---|---|
  | AIR-020R | Available (AI+, Fanless) | NV Orin Nano, 67 TOPS; JetPack 6.2, Ubuntu 20.04; 2x GbE, 2x USB, 2x COM, DIO; 12-24 VDC | -10~55°C | — |
  | AIR-021 | Available (AI+) | NV Orin Nano/NX, 67/100 TOPS; HDMI, 2x M.2; 2x GbE, 2x USB, 2x COM, CAN; 12-24 VDC | -10~50°C | — |
  | AIR-075A | Available (AI+, Fanless) | NV Thor T5000, 2070 TFLOPS (FP4); HDMI, DP, 3x M.2; 4x 10 GbE, 4x USB3; 12-24 VDC | -15~40°C | — |
  | AIR-075B | Developing (AI+) | NV Thor T4000, 1200 TFLOPS (FP4); HDMI, DP, 3x M.2; 2x 10 GbE, 4x USB3; 12-24 VDC | -20~50°C | Oct'26 |
  | AIR-022 | Planning (AI+, Fanless) | NV Orin Nano 2, 78 TOPS; HDMI, 2x M.2; 2x 10GbE, 2x USB, 2x COM, CAN; 12-24 VDC | -10~50°C | Q4'26 |
  | AIR-073 | Planning (AI+, Fanless) | NV Thor T3000/T2000, 200 TOPS; HDMI, 2x M.2; 2x 10GbE, 2x USB, 2x COM, CAN; 12-24 VDC | -10~50°C | Q4'26 |
  | AIR-030 | Available (AI+, Fanless) | NVIDIA AGX Orin
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_01_r19c1 -->
- **slides_and_charts_EI_EI_slide_02_r19c10** (Row 19, Col 10, 1803x962): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_02_r19c10.png)
    # Accelerate Edge AI Development（加速邊緣 AI 開發）
  
  ## 應用場景（AI Ecosystem for Applications）
  - Robotic AI（機器人 AI）
  - Surveillance AI（監控 AI）
  - Vision AI（視覺 AI，圖中标為 Vison AI）
  - Gen. AI / LLM（生成式 AI）
  - Medical AI（醫療 AI）
  - 涵蓋領域：Safety & security、medical imaging、robotic、Manufacturing、LLM
  
  ## 軟體與開發生態系
  | 類別 | 內容 |
  |---|---|
  | Scale AI Development | Edge AI SDK、AI benchmark、Remote management、Real-time analysis |
  | AI Integrated Solution Pack | Hailo AI SW Suite、Intel OpenVINO、NVIDIA AI Enterprise、Issac、ROS2、Holiscan、Metropolis |
  | 右側箭頭套件 | NVIDIA AI Enterprise、Edge AI SDK、Canonical Ubuntu、OpenVINO、Hailo AI Suite |
  
  ## 硬體產品線
  | 產品線 | 型號系列 |
  |---|---|
  | Edge AI Accelerator Module（加速模組） | EAI Series |
  | Edge AI Inference System（推論系統） | AIR-000 / AIR-100 / 300 / 400 Series |
  | Edge AI Server（邊緣 AI 伺服器） | AIR-400 / 500 Series |
  
  ## 合作夥伴 / 平台品牌
  - AMD
  - Intel
  - NVIDIA
  - Hailo
  - Qualcomm
  
  > 備註：此圖未提供價格、百分比趨勢、MP/EOL/Phase-in 日期或組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_02_r19c10 -->
- **slides_and_charts_EI_EI_slide_03_r20c27** (Row 20, Col 27, 1758x925): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_03_r20c27.jpg)
    # 1H 2026 Edge AI Marketing Plan
  
  ## 一、Theme Focus Campaigns（主題行銷活動）
  
  | 月份 | 主題 / 活動 | 內容 / 產出 |
  |---|---|---|
  | March | Digital Twin: Building a Photorealistic Environment Powered by Edge AI HPC | EDM、banners、social post |
  | March | 2026 Edge AI Solutions Brochure | Value Proposition、Software Services、Case Studies、Product Selection |
  
  ## 二、New Product Launch（新產品發表）
  
  | 月份 | 產品型號 | 平台 / 規格 | 動作 |
  |---|---|---|---|
  | April | AIR-075 Edge AI Systems | powered by NVIDIA Jetson Thor | PR |
  | April | AIR-055 Edge AI Systems | powered by Qualcomm Dragonwing IQ-9075（圖示 Up to 100 TOPS） | PR, Video |
  | August | AIR-540 Edge AI HPC | powered by AMD EPYC 8004，supporting 4 GPU cards | PR |
  
  ## 三、Edge AI Webinar（網路研討會）
  
  | 月份 | 地點 / 主題 |
  |---|---|
  | March | Boost NVIDIA Jetson Thor AI Development with Software Services in USA |
  | May | Boost NVIDIA Jetson Thor AI Development with Software Services in Taiwan |
  
  **Webinar 內容大綱：**
  - Advantech's NVIDIA Jetson Thor Solutions
  - Advantech Software Service Overview
  - Hands-on Session
  
  **Webinar 涵蓋產品 / 服務：**
  - AIR-075
  - AIR-420
  - Edge AI SDK
  - NVIDIA Enterprise service
  
  ## 關鍵型號彙整（供 Sales 查詢）
  - **AIR-075**：NVIDIA Jetson Thor 平台（April 發表 PR；Webinar 涵蓋）
  - **AIR-055**：Qualcomm Dragonwing IQ-9075 平台，Up to 100 TOPS（April 發表 PR/Video）
  - **AIR-540**：AMD EPYC 8004 平台，支援 4 張 GPU 卡（August 發表 PR）
  - **AIR-420**：Webinar 涵蓋產品
  
  ## 涉及品牌 / 平台
  - Advantech（自有品牌）
  - NVIDIA（Jetson Thor、Enterprise service）
  - Qualcomm（Dragonwing IQ-9075）
  - AMD（EPYC 8004）
  
  > 註：本簡報未出現具體組織人名。
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_03_r20c27 -->
- **slides_and_charts_EI_EI_slide_04_r50c1** (Row 50, Col 1, 1773x996): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_04_r50c1.jpg)
    # Advantech AIR-021 — Edge AI Inference System
  
  ## 產品定位
  - **型號**：AIR-021
  - **類別**：Edge AI Inference System / AI Box for Detection and Inspection
  - **主軸**：Accelerate Vision AI with Jetson Orin-Ready Platform
  - **支援模組**：NVIDIA Jetson Orin NX、NVIDIA Jetson Orin Nano
  - **SDK**：EdgeAI SDK / JetPack™ 6.2
  
  ## 生命週期時程
  | 事件 | 日期 |
  |---|---|
  | MP Product | Feb '26 |
  | Phase in | 2026 / Feb |
  | Longevity (EOL) | 2032 / Feb |
  
  ## 關鍵規格
  - **AI 效能**：最高 157 TOPS
  - **TDP**：可彈性配置（Flexible TDP）
  - **散熱**：支援風扇與無風扇（fanless）散熱選項
  - **工業 I/O**：8x DIO、雙 RS232/422/485、雙 Ethernet（2.5G + 1G）
  - **無線擴充**：4G/5G、Wi-Fi/Bluetooth（選配）
  
  ## 相機連接性
  - 支援 MIPI CSI、USB3，可擴充至 GMSL2 相機
  - MIPI over USB-C（最長 1.5m）
  - 最多 4x GMSL2 相機（經擴充）
  - 彈性 I/O，支援即時多相機視覺系統
  
  ## Edge AI 與 LLM 能力
  - 整合 Advantech Edge AI SDK 與 Gen Studio
  - 透過 **aiDAPTIV+** 方案支援邊緣端微調 LLM 推論
  - 提供更深度、自適應的邊緣智慧
  
  ## 應用場景
  - AOI Inspection（自動光學檢測）
  - Patrol Robot（巡邏機器人）
  - AMR、工業自動化、智慧監控
  
  ## 品牌
  - Advantech（研華）
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_04_r50c1 -->
- **slides_and_charts_EI_EI_slide_05_r50c10** (Row 50, Col 10, 1777x1000): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_05_r50c10.jpg)
    # ARM SoC Series New Star Products
  
  | 型號 | 狀態 | 算力 (Dense/Sparse) | 運算精度 | 平台 / SoC | OS / SDK | 應用場景 | MP 日期 |
  |---|---|---|---|---|---|---|---|
  | **AIR-021** | Developing | 78 / 157 TOPs | INT8 | NVIDIA Jetson Orin NX / Orin Nano | Ubuntu 22.04 with JetPack 6.2 | AOI Defect Inspection | Feb/2026 |
  | **AIR-055** | Developing | 100 / 200 TOPs | INT8 | Qualcomm IQ9075M (Dragonwing IQ9) | Ubuntu 22.04 | Semi-Outdoor AMR | Apr/2026 |
  | **AIR-075** | Developing | 1035 / 2070 TFLOPs | FP4 | NVIDIA Jetson Thor T5000 | Ubuntu 24.04 with JetPack 7.0 | Smart Factory | Apr/2026 |
  
  ## 產品定位
  - **AIR-021**：Unleashing Powerful Edge AI Potential at the Edge
  - **AIR-055**：High Performance AI, Multi-Camera Connectivity
  - **AIR-075**：Unleash PFLOPS-Class on Edge AI
  
  ## 備註
  - 三款產品狀態皆為 **Developing**（開發中）。
  - AIR-021 與 AIR-075 採用 NVIDIA Jetson 平台；AIR-055 採用 Qualcomm Dragonwing IQ9 平台。
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_05_r50c10 -->
- **slides_and_charts_EI_EI_slide_06_r82c1** (Row 82, Col 1, 1766x994): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_06_r82c1.jpg)
    ## AIR-055 — Edge AI Inference System
  
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | AIR-055 |
  | 產品定位 | Qualcomm Dragonwing Industrial Edge AI BOX / AI Box for Detection and Inspection |
  | SDK | Edge AI SDK |
  | MP Product | Apr '26 |
  | Phase in | 2026 / Apr |
  | Longevity | 2038 / Apr |
  | 生命週期 | 13 年 |
  | 品牌 | Advantech |
  
  ### Features
  
  **High-Integration I/O for Imaging AI**
  1. Dual USB Type-C with MIPI CSI D-PHY，可直接輸入相機訊號
  2. 透過 adapter module 支援最多 8x GMSL2 cameras
  3. Dual 2.5GbE LAN，可選 PoE，高速影像串流
  
  **Modular Design for System Flexibility**
  1. 3x M.2 slots（NVMe、Wi-Fi/BT、5G/LTE）
  2. 支援本地儲存與無線傳輸
  3. 工作溫度 -20°C ~ 60°C，適合現場與邊緣部署
  
  **Integrated AI Inference Framework**
  1. 支援 Phison aiDAPTIV+，超快速推論與高效模型壓縮
  2. 相容 Advantech Edge AI Inference Kit — 隨插即用模型部署與 OTA 管理
  3. 無縫連接 Advantech DeviceOn，遠端設備管理、健康監控與車隊級更新
  
  **Stable for deployment. Supported for the long run.**
  1. 穩定平台基礎，確保長期部署無憂
  2. 13 年生命週期支援，降低總體營運成本（TCO）
  
  ### Applications
  - Industrial Robotics（工業機器人）
  - Patrol Robot（巡邏機器人）
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_06_r82c1 -->
- **slides_and_charts_EI_EI_slide_07_r83c10** (Row 83, Col 10, 1773x997): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_07_r83c10.jpg)
    # AIR-075 產品摘要（Edge AI Inference System）
  
  ## 基本資訊
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | AIR-075 |
  | 產品定位 | AI Box for Detection and Inspection；Unleash PFLOPS-Class on Edge AI |
  | 平台/SDK | NVIDIA Jetson Thor；Edge AI SDK |
  | 廠商 | ADVANTECH |
  | MP Product | Apr '26 |
  | Phase in | 2026 / Apr |
  | Longevity | 2032 / Apr |
  
  ## Features
  
  ### Ultra-Scale Compute & Adaptive Power
  1. Jetson Thor 提供最高 1 PFLOPS FP8 / 2 PFLOPS FP4
  2. System TDP 可調 75 – 130 W (MAXN)
  3. 低噪音主動散熱維持 –20 ~ 60 °C 效能
  
  ### Advanced Multi-Camera Connectivity
  1. 4 × USB-C，原生 4-lane MIPI CSI-2，支援超高解析度（最高 8K）影像感測器
  2. GMSL 相容性——搭配 **AMO-0211** 支援長距離、高頻寬相機連結，用於工業與機器人視覺
  
  ### Comprehensive Industrial Interface Suite
  1. 4 x 10 GbE GbE（可選 PoE），用於高頻寬網路與相機
  2. 2x USB-A + 2x USB-C/DP ALT，支援高解析度相機、TOF 相機及其他高頻寬週邊
  3. 8 bit DIO、2x RS-232/485、2x CAN Bus、12-24 V Phoenix DC-in
  
  ### On-Box AI Toolkit & Accelerated Deployment
  1. 預裝 Edge AI SDK，提供拖放式模型匯入、自動 FP8/FP4 量化、即時效能調校
  2. Wise **DeviceOn** Orchestration Suite，將部署時間從數週縮短至數小時
  
  ## Applications
  - Industrial Robotics（工業機器人）
  - Real-time AI Analytics（即時 AI 分析）
  
  > 備註：此簡報未含價格/百分比趨勢與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_07_r83c10 -->
- **slides_and_charts_EI_EI_slide_08_r117c1** (Row 117, Col 1, 1771x995): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_08_r117c1.jpg)
    # AIR-355 產品關鍵資訊
  
  ## 基本定位
  - **產品型號**：AIR-355
  - **產品類別**：Edge AI Inference System（邊緣 AI 推論系統）
  - **定位描述**：Hybrid Edge AI Platform for Vision Inspection and Intelligent Inference（視覺檢測與智慧推論之混合邊緣 AI 平台）
  - **平台標語**：Industrial Edge AI Platform for Vision, Reasoning, and Inspection
  - **軟體框架**：Edge AI SDK
  - **供應商**：Advantech（研華）
  
  ## 生命週期時程
  | 里程碑 | 日期 |
  |---|---|
  | MP（量產）/ Phase-in | 2026 / Oct |
  | Longevity（長期供貨） | 2036 / Sep |
  
  ## Features（產品特色）
  
  ### Panther Lake Platform with MXM Type A Expansion
  1. 採用 Intel® Panther Lake 平台，整合 CPU、iGPU、NPU 架構，提供高效且持續的 AI 推論。
  2. 支援 MXM Type A GPU 擴充，最高 **60W**，可於需要時進行混合 AI 運算設計，強化進階視覺處理與 AI 加速。
  3. 設計著重長期可靠性、熱穩定性與可擴展效能，對應工業 Edge AI 部署。
  
  ### Optimized for Detection and Inspection Workloads
  1. 系統架構專為視覺中心 AI 應用打造，含即時檢測與自動化檢查。
  2. 適用於 AOI、工業視覺與行動機器人感知場景。
  3. 強調連續運算下的持續推論效能，而非短期峰值吞吐量。
  
  ### High-Speed Industrial Networking and Camera Connectivity
  1. 配備 **2× 10GbE** 與 **2× 2.5GbE**（支援 TSN）乙太網路埠，提供具決定性、低延遲的視覺與控制網路資料傳輸。
  2. 支援彈性攝影機連接選項，對應多元工業視覺部署。
  3. 網路與 I/O 設計針對即時檢測系統與時間敏感自動化環境。
  
  ### Edge AI Software and Advanced Vision Intelligence
  1. 整合 Advantech Edge AI 軟體框架，加速 AI 應用開發與系統部署。
  2. 支援進階視覺智慧工作流，含邊緣端 Vision-Language 推論。
  3. 使檢測系統從傳統檢測演进至高階語意理解與 AI 輔助決策。
  
  ## Applications（應用場景）
  - **Semantic AOI**（語意自動光學檢測）
  - **Advanced Surgical Navigation**（進階手術導航）
  
  ## 關鍵規格數字速查
  | 項目 | 規格 |
  |---|---|
  | 平台 | Intel Panther Lake（CPU + iGPU + NPU） |
  | GPU 擴充 | MXM Type A，最高 60W |
  | 有線網路 | 2× 10GbE + 2× 2.5GbE（TSN） |
  | 軟體 | Edge AI SDK / Advantech Edge AI 框架 |
  
  > 備註：本簡報未提供價格、百分比趨勢、替代型號或組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_08_r117c1 -->
- **slides_and_charts_EI_EI_slide_09_r117c11** (Row 117, Col 11, 1771x993): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_09_r117c11.jpg)
    # Advantech AIR-410 — Edge AI Inference System
  
  ## 產品定位
  - **型號**：AIR-410
  - **類別**：Edge AI Workstation / Compact Workstation for Edge AI Inference
  - **GPU 支援**：Supporting One PCIe GPU（1x Full height GPU Compatible）
  - **平台技術**：AMD Ryzen Embedded、NVIDIA RTX、Edge AI SDK
  
  ## 生命週期 (Longevity)
  | 階段 | 日期 |
  |---|---|
  | Phase in | 2025 / 09 |
  | Longevity (EOL 參考) | 2034 / 12 |
  
  ## Features
  
  ### Integrated AI CPU with 1x Full height GPU Compatible
  1. AMD Ryzen 8040 processor，up to 54W，total 39TOPS (CPU+iGPU+iNPU)
  2. Compatible with NVIDIA & Qualcomm graphic card
  
  ### Precision Software for Edge AI Applications
  1. Compatible with NVIDIA pre-trained AI models
  2. Edge AI SDK：Accelerate inference performance evaluation
  
  ### Versatile I/Os and Expansion for Vision AI
  1. 1x DP 1.4 up to 3840x2160@60Hz；1x HDMI 2.1 3840*2160@120Hz
  2. 1x M.2 M-key；2x swappable 2.5" SSD/HDD，up to 10TB storage
  
  ### Innovative Design for an Edge AI Server
  1. Smart fan control to optimize heat dissipation and noise
  2. Compact size (17L) with built-in 850W PSU
  
  ## Applications
  - Manufacturing
  - Defect Inspection
  - LLM Fine-tuning
  
  ## Materials / 資源
  - Product Page（QR Code）
  - Datasheet（QR Code）
  
  ## 品牌
  - Advantech
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_09_r117c11 -->
- **slides_and_charts_EI_EI_slide_10_r151c1** (Row 151, Col 1, 1772x990): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_10_r151c1.jpg)
    # Intel AIR-411 Edge AI Inference System
  
  ## 產品定位
  - **型號**：AIR-411
  - **類別**：Edge AI Workstation / Compact Workstation for Edge AI Inference
  - **GPU 支援**：支援 1 張 PCIe GPU
  - **SDK**：Intel Edge AI SDK
  
  ## 生命週期時程
  | 階段 | 日期 |
  |---|---|
  | Phase in | 2026 / 07 |
  | Longevity | 2036 / 01 |
  
  ## Features
  
  ### Most Optimizations Intel Bartlett Lake S AI System
  1. 採用 Intel Bartlett Lake S，最高 65W TDP
  2. 支援 Intel® Arc™ Pro B60，2x DDR5 SODIMM 最高 96GB
  3. 內建 850W PSU 提供 GPU 卡 AI 運算電力
  
  ### Precision Software for Edge AI Applications
  1. 相容 Windows 11 LTSC 與 Ubuntu 24.04 LTS OS
  2. Edge AI SDK：加速推理效能評估
  3. 相容 Pre-trained AI models
  
  ### Superior Design and Easily Installation
  1. 設計為靜音風扇運轉，具智慧風扇控制
  2. 極緊湊尺寸（GPU AI 系統）：W240 x H190 x D380.7 mm
  3. 易於組裝 GPU、儲存與 M.2 模組
  
  ### Innovative Design for an Edge AI Server
  1. 智慧風扇控制以優化散熱與噪音
  2. 緊湊尺寸 (17L) 內建 850W PSU
  
  ## Applications
  - LLM AI Inference
  - Medical Image Analysis
  - AOI Inspection
  
  ## Materials / Product Page
  - Product Page：Coming Soon...
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_10_r151c1 -->
- **slides_and_charts_EI_EI_slide_11_r151c11** (Row 151, Col 11, 1765x985): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_11_r151c11.jpg)
    # AIR-420 — Scalable Edge AI HPC for Generative AI
  
  ## 產品定位與時程
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | AIR-420 |
  | 產品類別 | Edge AI HPC（AMD RYZEN 7000/9000 series, AM5） |
  | 技術平台 | AMD Ryzen Embedded、NVIDIA RTX、Edge AI SDK |
  | MP（量產） | Product in Dec |
  | Phase in | 2025 / 10 |
  | Longevity（長效） | 2032 / 10 |
  | 品牌 | Advantech |
  
  ## Features
  
  ### PCIe-Optimized Powerhouse Edge AI Server
  1. AMD RYZEN 7000/9000 series processor，最高 12 cores
  2. 支援 DDR5，最高 192GB
  3. 共 4 個 PCIe slots：2 個 for AI cards、2 個 for add-on cards
  
  ### High-Capacity I/O for Edge AI Bandwidth
  1. 1x 20Gbps、4x 10Gbps USB Gen3.2 ports（資料傳輸）
  2. 1x 10GbE、2x 2.5GbE LAN（串流資料）
  3. 1x M.2 Key M for NVMe & 1x M.2 Key E for Wi-Fi 7
  
  ### Precision Software for Edge AI Applications
  1. GenAI Studio：No-code GUI，簡化 LLM training
  2. Edge AI SDK：加速 inference 效能評估
  
  ### Innovative Design for an Edge AI Server
  1. Compact 28.6L 機箱，支援 dual 3.9-Slot Graphics
  2. Smart fan control，最佳化散熱與噪音
  3. Redundant power supply，高可靠性
  
  ## Applications
  - LLM Post Training
  - Customer Service
  - Defect Inspection
  
  ## Materials
  - Product Page（含 QR Code）
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_11_r151c11 -->
- **slides_and_charts_EI_EI_slide_12_r189c1** (Row 189, Col 1, 1773x995): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/EI/EI_slide_12_r189c1.jpg)
    ## 產品識別
  
  | 項目 | 內容 |
  |---|---|
  | 產品型號 | **AIR-540** |
  | 產品線 | Edge AI HPC |
  | 品牌 | ADVANTECH（研華） |
  | 平台 | AMD Embedded Solutions，AMD EPYC 8004 series (SP6) |
  | 定位 | Born for LLM Post-Training / Maximize Local LLM Performance for Enterprises |
  
  ## 關鍵日期
  
  | 里程碑 | 日期 |
  |---|---|
  | MP（量產） | Aug '26 |
  | Phase in | 2026 / 08 |
  | Longevity（長期供貨） | 2033 / 09 |
  
  ## Features
  
  **Server-Grade AI Platform at the Edge**
  - AMD EPYC 8004 series 處理器，最高 **64 cores**
  - 支援 DDR5 RDIMM，最高 **576GB**
  - 支援 **4x GPU** 卡進行 AI 加速
  - 最高 **364 TFLOPS** 單精度（single-precision）效能
  
  **Comprehensive I/O and Scalability**
  - **4x PCIe Gen5 x16** slots（高頻寬與傳輸速度）
  - **2x USB Gen3.2** ports（大量數據傳輸）
  - **2x 10GbE、2x 2.5GbE** LAN（低延遲數據擷取）
  
  **Off-the-shelf Solution for LLM Finetune Training**
  - 整合 **aiDAPTIV+** 技術，支援 on-prem **140B** 開源 LLM 微調訓練
  - **GenAI Studio** 提供 no-code GUI，降低 LLM 訓練門檻
  - 提供 **NVIDIA AI Enterprise** 選項
  
  **Innovative Design for an Edge AI Server**
  - 智慧風扇演算法，最佳化噪音控制
  - 冗餘電源供應，提升可靠性
  
  ## Applications
  
  - LLM Post Training
  - Customer Service
  - AI Agent Host
  
  ## Materials
  
  - Product Page：**Coming Soon...**
  
  > 備註：本簡報未含價格/百分比趨勢、替代型號與組織人名資訊。
  <!-- VLM_DETAIL:slides_and_charts_EI_EI_slide_12_r189c1 -->

### Sheet: SA (1 slides)
- **slides_and_charts_SA_SA_slide_01_r1c13** (Row 1, Col 13, 508x153): [View Original Slide](https://eiot.blob.core.windows.net/product/images/slides_and_charts/SA/SA_slide_01_r1c13.jpg)
    ## Intel® Xeon® D-1700 Processors — COM Express 模組規格
  
  - **處理器**：Intel® Xeon® D-1700 Processors
  - **模組規格**：COM Express R3.0 Basic Module Type 7 pin out
  - **核心數**：4~10 core processor，max. TDP 67W
  - **高速乙太網路**：4 x 10GBASE-KR interfaces, one GbE
  - **擴充介面**：
    - PCIe x16 Gen4
    - PCIe x8
    - PCIe X8, 4PCIe X1
    - 4 USB3.0
    - 2 SATA3
  - **軟體支援**：SUSI, DeviceOn and Edge AI Suite
  
  ## 下載資源
  
  - Datasheet (PDF)
  - **Documents & Downloads**（圖中紅圈標示處）
  <!-- VLM_DETAIL:slides_and_charts_SA_SA_slide_01_r1c13 -->

