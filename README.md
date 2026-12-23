# 雲端共構｜Cloud Nexus

Hybrid Cloud Architecture, System Integration & Resource Optimization

## 01｜開發動機
學習雲端運算時，我開始思考大型電商在促銷期間如何增加運算資源，以及新舊系統如何整合。本專案以 Amazon 的促銷情境為靈感，透過模擬理解混合雲、資料一致性與成本管理。所有數據與架構均為教學假設，非 Amazon 內部資料或 AWS 報價。

## 02｜研究問題
1. 平日應保留多少基礎容量？尖峰需要租用多少資源？
2. 自有資料中心與公有雲如何整合？如何避免庫存超賣？
3. 資源策略如何影響成本、容量缺口與服務穩定性？

## 03｜架構概念
```mermaid
flowchart TD
 U[購物請求] --> L[流量分配]
 L --> A[自有資料中心]
 L --> B[公有雲彈性資源]
 A --> I[統一訂單與庫存介面]
 B --> I
 I --> D[權威庫存資料]
```
此為概念模型，未實際部署。跨環境連線、認證、資料延遲與故障處理均待研究。

## 04｜實驗設計
- A：固定自有容量（平日 3 台）
- B：自有容量加尖峰雲端租用
- C：全公有雲動態擴展
- 控制變數：同一組每小時請求速率、單台容量、觀察期間。
- 比較指標：容量缺口、成本、容量利用率；後續加入延遲與可用性。

## 05｜學習進度
- [x] 第一章：基礎概念測驗及訂正（首次 60/100）
- [ ] 第二章：伺服器、CPU、RAM、網路與儲存
- [ ] 第三章：虛擬化與雲端部署
- [ ] 第四章：負載平衡與彈性擴展（初始模擬已提供，待親自驗證）
- [ ] 第五章：混合雲網路與系統整合
- [ ] 第六章：訂單、庫存與資料一致性（初始教學範例已提供）
- [ ] 第七章：成本與效能最佳化
- [ ] 第八章：實驗分析與研究限制

## 06｜執行
Python 3.10+，無額外套件，無需 AWS 帳號。
```sh
python experiments/capacity.py
python experiments/inventory.py
python -m unittest discover -s tests -v
```
先閱讀 [實驗說明](docs/experiment-01.md)，修改參數，記錄預測與實際結果。

## 07｜限制與貢獻
初始程式由 AI 協助建立，研究問題源於自主學習討論。尚未進行真實雲端部署、負載測試或學術驗證。成本僅為假設的每小時容量成本與混合雲額外費用，不是完整 TCO。容量缺口不是實測失敗率；模型未考慮擴展延遲、排隊、網路限制與資料庫瓶頸。

## 08｜Languages & Tools 技術分工

| 語言或工具 | 用途 | 進度 |
|---|---|---|
| Python | 容量、成本與庫存模擬 | 初始範例 |
| JavaScript | Round Robin、LeetCode、互動模擬 | 初始範例 |
| SQL | 訂單與庫存交易、資料整合 | 初始練習 |
| HTML / CSS | 實驗視覺化 | 規劃 |
| TypeScript / Node.js / Vue | 型別、後端與前端整合 | 規劃 |
| Go | 並行處理與雲端服務 | 規劃 |
| R | 統計分析與實驗比較 | 規劃 |
| Java / Rust / C / C++ | 企業後端或底層效能延伸選修 | 規劃，非核心 |
| Shell / Batchfile | macOS/Linux 與 Windows 自動化 | 初始腳本 |
| PowerShell | 跨平台維運延伸 | 規劃 |
| YAML / HCL | CI 工作流程與基礎設施組態 | 規劃 |

LeetCode 是練習平台；Node.js 是執行環境；Vue 是框架；YAML 與 HCL 為組態相關格式／語言。核心學習順序：JavaScript → SQL → Python → Go → R → 部署工具。

## 09｜LeetCode 學習路線（待親自完成）

| 題號 | 主題 | 應用連結 |
|---|---|---|
| 1 | Two Sum | Hash Map 基礎 |
| 232 | Implement Queue using Stacks | 訂單佇列 |
| 933 | Number of Recent Calls | 流量觀測 |
| 146 | LRU Cache | 快取 |
| 621 | Task Scheduler | 排程概念 |
| 207 | Course Schedule | 部署相依性 |
| 175 | Combine Two Tables | SQL JOIN |
| 183 | Customers Who Never Order | 資料表關聯 |

題目與雲端情境為概念類比，不是實際企業演算法。未宣稱已解題或提交 LeetCode。

JavaScript 範例：`node experiments/round-robin.js`；SQL 練習使用 SQLite，可透過 `python experiments/sql_demo.py` 執行。Windows 使用 `scripts/run-tests.bat`，macOS/Linux 使用 `sh scripts/run-tests.sh`（需 Python 與 Node.js）。
