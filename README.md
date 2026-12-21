# quote-share · 任务清单对外页

扬中市阀门厂对外资料共享页，GitHub Pages 托管，链接固定不变。

- 站点：https://XP13812351235.github.io/quote-share/
- 对外文件目录：**只有一个** `任务清单/`（PDF 放这里）
- 首页列表：优先实时读 GitHub API；读不到时用仓库内 `files.json` 静态快照兜底

## 怎么更新

1. 把新 PDF 传到 `任务清单/`（网页上传或 git push 均可），同名的直接覆盖即为更新。
2. 上传后刷新页面即可看到，链接不用换（列表是实时读的，不需要额外操作）。
3. 想让「静态兜底」也跟上，则重新生成 `files.json`（`python3 scripts/gen_list.py`，或让助手代跑）。

## 结构

```
index.html            首页（优先 GitHub API，兜底 files.json）
files.json            静态清单快照：generated 时间 + 文件名 + 字节数
任务清单/              对外 PDF 目录（本页只认这一个目录）
scripts/gen_list.py   生成 files.json 的脚本（可选，用于刷新兜底快照）
```

## 说明

- 仅收录对外版本，不含内部成本价、核价过程、供应商来源。
- 目录里以 `.` 开头的文件（如 `.gitkeep`）不会出现在清单里。
- 本仓库使用的 GitHub 凭据没有 `workflow` 权限，因此**没有配置 GitHub Actions 自动刷新**；静态快照靠手动/助手重跑脚本。
