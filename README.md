# quote-share · 任务清单对外页

扬中市阀门厂对外资料共享页，GitHub Pages 托管，链接固定不变；每个文件另给国内 CDN 镜像直链。

- 主站：https://XP13812351235.github.io/quote-share/
- 对外文件目录：**只有一个** `任务清单/`（PDF 放这里）
- 清单：`files.json`（含 `ref` 提交号，镜像链接按提交号取文件，避免 CDN 缓存旧版）

## 镜像机制（2026-12-21 建立）

| 项 | 说明 |
|---|---|
| 镜像域名 | 主用 `cdn.jsdelivr.net`，备用 `fastly.jsdelivr.net`、`gcore.jsdelivr.net`（三者为同一服务不同节点） |
| 镜像地址 | `https://cdn.jsdelivr.net/gh/XP13812351235/quote-share@<ref>/任务清单/<文件名>` |
| `ref` 从哪来 | `files.json` 的 `ref` 字段，等于该文件所在提交的 commit sha；页面读它拼镜像链接 |
| 为什么用提交号 | jsDelivr 对分支（`@main`）有较长缓存，用 commit sha 才能保证镜像与本次上传严格一致 |
| 能力边界 | jsDelivr 对 `.html` 返回 `text/plain`，**只能镜像 PDF/JSON 等文件，不能镜像整页**；页面本体仍走 github.io |

## 上传流程（每次加文件）

1. 提交 1：把 PDF 推到 `任务清单/`，记下这次提交 sha。
2. 提交 2：更新 `files.json`，`ref` 写提交 1 的 sha，`files` 列全部对外文件。
3. 等 Pages 重建 `built`，然后验证：首页 200、`files.json` 200、主站 PDF 直链 200、jsDelivr 镜像直链 200。
4. 客户拿到的永远是同一个主站链接；主站打不开就点文件后的「镜像」。

## 结构

```
index.html            首页（实时 API 列表 + 镜像链接，兜底 files.json）
files.json            清单快照：generated / ref（提交号）/ dir / files
任务清单/              对外 PDF 目录（本页只认这一个目录）
scripts/gen_list.py   生成 files.json 的脚本（不含 ref，ref 由上传时补齐）
```

## 说明

- 仅收录对外版本，不含内部成本价、核价过程、供应商来源。
- 删除文件后，历史提交里仍可查到内容，敏感文件不要误传公开仓库。
- 本仓库使用的 GitHub 凭据没有 `workflow` 权限，因此没有配置 GitHub Actions 自动刷新，`files.json` 由上传流程手动更新。
