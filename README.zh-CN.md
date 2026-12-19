[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# 公开网页增量采集、SHA-256 哈希判重与指数退避 API 入库管道

[![CI](https://github.com/mrhusiling/web-crawl-to-api-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/web-crawl-to-api-pipeline/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/在线作品集-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **基于纯标准库 `HTMLParser` 自动剥离 `<script>/<style>` 噪音与同域高优链接筛选，利用 SQLite 记录内容 SHA-256 哈希跳过未变更页面，并对 `429/5xx` 执行指数退避重试，同时生成 Excel 同步台账。**

---

## 执行过程演示与成品预览

![Live Execution Demo](assets/demo.gif)

### 处理前后对比（Before 原始输入 → After 成品交付）

![Before and After Preview](assets/preview.png)

> **隐私脱敏说明**：演示图、日志与测试样本中的实体名、邮箱、域名及单号均已按规范使用 `**` 脱敏处理，仓库仅保留通用核心技术实现，不含任何硬编码密钥或真实业务端点。

---

## 适用客户与解决的业务痛点

| 目标客户群体 | 人工痛点 | 自动化收益 |
| :--- | :--- | :--- |
| **B2B 目录与供应链运营团队** | 每天全量重抓并重复推送未变化页面，浪费接口配额与算力 | SQLite 存储正文 SHA-256 哈希，未变动页面自动 `UNCHANGED` 跳过 |
| **后端集成开发团队** | 目标站或接收 API 偶发 `429`/`503` 导致整批同步任务中断 | 内置指数退避重试机制，自动熬过瞬时限流与抖动 |
| **轻量环境部署需求** | 部分服务器或沙盒不便编译 `lxml` 等 C 扩展解析库 | 零第三方解析依赖，纯标准库 `HTMLParser` 自动提取标题与核心正文 |

---

## 核心功能与处理流程

```mermaid
flowchart LR
    A["Public Target Pages"] --> B["CleanHTMLParser + Same-Host Priority Links"]
    B --> C["SHA-256 Hash vs SQLite State"]
    C -- "Unchanged" --> D["Skip API Call"]
    C -- "Created / Updated" --> E["POST with Exponential Backoff (429/5xx)"]
    E & D --> F["Styled .xlsx + utf-8-sig Sync Ledger"]
```

- **纯标准库洁净解析**：自动过滤脚本/样式/SVG 噪音，提取可索引纯文本。
- **同域高价值路由过滤**：优先采集产品、服务、联系页，屏蔽外部广告跳转。
- **SQLite 增量哈希状态库**：精确区分为 `CREATED`、`UPDATED`、`UNCHANGED`。
- **合规导出审计表**：输出含状态与 HTTP 响应码的 `.xlsx` 与 `.csv`。

---

## 核心代码片段

```python
row = conn.execute("SELECT content_hash FROM crawl_state WHERE slug = ?", (item["slug"],)).fetchone()
if row and row[0] == item["content_hash"]:
    return "UNCHANGED"
```

---

## 快速运行与自动化测试

```bash
pip install -r requirements.txt
python crawler_pipeline.py --output-dir out
# 运行单元测试：
python -m unittest discover -s tests -v
```

---

## 需要定制自动化脚本？

欢迎通过 [mrhusiling.github.io](https://mrhusiling.github.io#estimator) 或发送邮件至 `mr.husiling@gmail.com` 提交 1–2 份样例（可脱敏），下单前先为您提供 **20 行免费预览结果**。
