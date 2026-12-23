# 雲端共構｜Cloud Nexus

> **Hybrid Cloud Architecture, System Integration & Resource Optimization**
>
> 從尖峰流量出發，理解不同運算環境如何共同支撐企業資訊系統。

[實驗說明](docs/experiment-01.md) · [資源配置](experiments/capacity.py) · [負載平衡](experiments/round-robin.js) · [庫存整合](experiments/inventory.sql) · [程式測試](tests/test_models.py)

**運算模擬與資料整合**

![Python](https://img.shields.io/badge/Python-Simulation-3776AB?logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Algorithms-F7DF1E?logo=javascript&logoColor=black)
![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)

**自動化與演算法學習**

![Shell](https://img.shields.io/badge/Shell-Automation-4EAA25?logo=gnubash&logoColor=white)
![Batchfile](https://img.shields.io/badge/Batchfile-Windows-0078D4)
![LeetCode](https://img.shields.io/badge/LeetCode-Learning_Roadmap-FFA116?logo=leetcode&logoColor=black)

## 專案開發目的

平時經常使用蝦皮及其他電子商務平台購物，尤其在雙十一、雙十二、Black Friday 等大型促銷活動期間，大量消費者可能同時瀏覽商品、領取優惠券、下單及付款。

在學習 Cloud Computing 的過程中，我開始好奇，這些電商平台平時所配置的伺服器，是否足以應付特殊節日突然增加的流量？如果需要額外租用雲端運算資源，原有的資訊系統又該如何與新增的雲端資源進行整合？

除了運算資源的配置，我也想進一步了解訂單處理、庫存同步、負載平衡及營運成本等問題。

因此，本專案以 Amazon 等大型電子商務平台的營運情境為研究案例，結合雲端運算、系統整合、資料結構、演算法及作業研究，透過模擬實驗，探索企業如何在有限的資源下兼顧系統效能、資料一致性與營運成本。

希望從自己日常接觸的購物經驗出發，逐步理解電商平台背後的資訊系統及雲端運算架構。

本專案為個人自主學習與模擬實驗，非 Amazon 或蝦皮官方專案；架構與數據皆為教學假設，並非電商平台內部資料或 AWS 實際報價。

## 核心功能與研究

| 模組 | 要解決的問題 | 方法與進度 |
| --- | --- | --- |
| [雲端資源配置](experiments/capacity.py) | 尖峰需求需要多少伺服器？ | Python 容量與成本模擬，初始範例 |
| [負載平衡](experiments/round-robin.js) | 如何分配使用者請求？ | JavaScript Round Robin，初始範例 |
| [混合雲系統整合](experiments/inventory.py) | 不同環境如何避免庫存超賣？ | Python 一致性概念模型 |
| [資料庫管理](experiments/inventory.sql) | 如何避免庫存扣減至負數？ | SQL 條件更新、SQLite 範例 |
| [跨平台自動化](scripts/) | 如何重複執行實驗與測試？ | Shell、Batchfile 腳本 |
| [LeetCode 學習](#leetcode--資料結構與演算法) | 如何將資料結構應用於企業情境？ | JavaScript、SQL 練習規劃 |
| 雲端效能與成本最佳化 | 如何兼顧成本、等待時間與可用性？ | 排隊理論、最佳化與統計分析，規劃中 |

## 系統架構｜System Architecture

```mermaid
flowchart TD
    U["電商使用者"] --> T["流量管理 / Load Balancing"]
    T --> A["自有資料中心 / On-premises"]
    T --> B["公有雲 / Cloud Bursting"]
    A --> I["系統整合層 / API & Identity"]
    B --> I
    I --> O["訂單與庫存服務"]
    O --> D[("權威庫存資料庫")]
    M["資源監控與成本管理"] -.-> A
    M -.-> B
```

上圖為**目標概念架構**，並非目前已部署的服務。現階段各實驗於本機獨立執行，尚未建立真實 API、網路連線、跨雲身分認證或自動擴展系統。

### 研究流程｜Research Workflow

```mermaid
flowchart LR
    A["假設促銷流量"] --> B["容量需求計算"]
    B --> C["三種資源策略"]
    C --> D["成本與容量缺口比較"]
    E["訂單與庫存情境"] --> F["整合前後比較"]
    D --> G["實驗紀錄與分析"]
    F --> G
```

## 雲端資源配置與成本管理

在相同的流量與單台伺服器容量假設下，比較三種資源配置策略。

| 策略 | 平日 | 促銷尖峰 |
| --- | --- | --- |
| Model A：固定自有設備 | 固定自有容量 | 維持原容量 |
| Model B：混合雲 | 固定自有容量 | 額外租用公有雲 |
| Model C：全公有雲 | 依需求租用 | 動態調整租用容量 |

假設單台容量為 $c$、每秒請求量為 $r$，理論需求台數：

$$
n = \left\lceil \frac{r}{c} \right\rceil
$$

容量缺口：

$$
G = \max(0, r - nc)
$$

比較指標為容量利用率、容量缺口與假設成本；反應時間、故障復原、排隊延遲與完整 TCO 尚待研究。現有成本模型包含自有設備、公有雲租用及混合雲額外費用，不代表完整企業成本。

## 系統整合與資料一致性

假設自有伺服器與公有雲同時接收訂單，若各自以未同步的庫存副本作為判斷依據，可能發生超賣。

```mermaid
flowchart LR
    A["自有伺服器：8 件"] --> C["統一庫存管理"]
    B["雲端伺服器：6 件"] --> C
    C --> D[("庫存：10 件")]
```

目前以 Python 比較獨立副本與統一庫存概念模型，並用 SQLite 條件更新示範單一資料庫的庫存扣減。尚未實作跨資料庫同步、並行交易測試、訂單去重、網路重試或分散式一致性協議。

## 技術與語言｜Technology Stack

| 技術層次 | 語言與工具 | 狀態 |
| --- | --- | --- |
| 資料結構與演算法 | JavaScript、LeetCode | Round Robin 初始實作；題目待親自完成 |
| 資料與系統整合 | SQL、SQLite | 初始實作 |
| 數學建模與模擬 | Python | 初始實作 |
| 跨平台自動化 | Shell、Batchfile | 已建立腳本 |
| 前端與視覺化 | HTML、CSS、TypeScript、Vue | 規劃 |
| 後端與並行運算 | Node.js、Go | 規劃（Node.js 已用於執行 JS 實驗） |
| 統計研究 | R | 規劃 |
| 雲端部署與維運 | Docker、AWS、YAML、HCL、PowerShell | 規劃 |
| 延伸系統研究 | Java、Rust、C、C++ | 選修，非核心 |

LeetCode 為練習平台；Node.js 為執行環境；Vue 為框架；YAML 與 HCL 為資料格式及組態語言。

## LeetCode × 資料結構與演算法

| 題目 | 學習重點 | 雲端應用類比 |
| --- | --- | --- |
| [1. Two Sum](https://leetcode.com/problems/two-sum/) | Hash Map | 快速查找 |
| [232. Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Queue | 訂單等待處理 |
| [933. Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Sliding Window | 流量觀測 |
| [146. LRU Cache](https://leetcode.com/problems/lru-cache/) | Cache | 高頻資料存取 |
| [621. Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Scheduling | 工作排程 |
| [207. Course Schedule](https://leetcode.com/problems/course-schedule/) | Graph / Topological Sort | 部署相依性 |
| [175. Combine Two Tables](https://leetcode.com/problems/combine-two-tables/) | SQL JOIN | 資料表整合 |
| [183. Customers Who Never Order](https://leetcode.com/problems/customers-who-never-order/) | SQL | 會員與訂單關聯 |

以上為學習規劃，並非已完成或提交的解題紀錄，也不是實際企業演算法的完整解法。

## 專案結構｜Repository Structure

```text
cloud-nexus/
├── README.md
├── .gitignore
├── docs/
│   └── experiment-01.md
├── experiments/
│   ├── capacity.py
│   ├── inventory.py
│   ├── inventory.sql
│   ├── round-robin.js
│   └── sql_demo.py
├── scripts/
│   ├── run-tests.bat
│   └── run-tests.sh
└── tests/
    └── test_models.py
```

## 本機執行

需要 Python 3.10+ 與 Node.js，不需要 AWS 帳號或額外 Python 套件。

```bash
git clone https://github.com/violet720/cloud-nexus.git
cd cloud-nexus
python3 experiments/capacity.py
python3 experiments/inventory.py
node experiments/round-robin.js
python3 experiments/sql_demo.py
```

測試：macOS / Linux 使用 `sh scripts/run-tests.sh`；Windows 使用 `scripts\run-tests.bat`（需 Python 與 Node.js）。

## 學習進度與開發方式

- [x] Cloud Computing 基礎觀念第一輪測驗與訂正
- [ ] Computing Infrastructure：伺服器、CPU、RAM、Storage、Network
- [ ] Virtualization & Cloud Deployment
- [ ] Load Balancing & Auto Scaling：初始模擬待親自驗證
- [ ] Hybrid Cloud & System Integration
- [ ] Database & Data Consistency：初始範例待深入操作
- [ ] Resource Optimization & Performance Analysis
- [ ] Research Evaluation

[實驗設計與操作說明](docs/experiment-01.md) · [單元測試](tests/test_models.py)

研究問題來自自主學習與討論，初始程式透過 AI 協作建立。後續以閱讀程式、修改參數、親自解題、測試及紀錄結果逐步驗證。尚未進行真實 AWS 部署、實際負載測試或學術驗證。

## 專案心得｜Project Reflection

過去學習公共行政時，常從制度及資源分配的角度思考問題。接觸雲端運算後，我開始好奇企業遇到尖峰需求時，除了增加設備，還需要如何讓不同的資訊系統共同運作。

希望透過這個專案，從理解伺服器與資料結構開始，逐步探索雲端資源配置、系統整合及企業營運之間的關係。目前仍在學習與模擬階段，希望能將理論與實際操作結合，而不只是記住技術名詞。

---

**Cloud Nexus｜雲端共構**

<sub>個人自主學習與研究實驗專案，非 Amazon 或 AWS 官方平台。</sub>

**Author Ying-Siou Hong**
