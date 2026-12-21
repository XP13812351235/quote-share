#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 files.json：扫描对外目录「任务清单」，输出文件名与字节数。

用法： python3 scripts/gen_list.py
输出： 仓库根目录 files.json
"""
import json
import os
import datetime

DIR_NAME = "任务清单"
OUT = "files.json"
TZ = datetime.timezone(datetime.timedelta(hours=8))


def main() -> int:
    files = []
    if os.path.isdir(DIR_NAME):
        for name in sorted(os.listdir(DIR_NAME)):
            if name.startswith("."):
                continue
            path = os.path.join(DIR_NAME, name)
            if os.path.isfile(path):
                files.append({"name": name, "size": os.path.getsize(path)})

    data = {
        "generated": datetime.datetime.now(TZ).isoformat(timespec="seconds"),
        "dir": DIR_NAME,
        "files": files,
    }
    with open(OUT, "w", encoding="utf-8") as fp:
        json.dump(data, fp, ensure_ascii=False, indent=1)
        fp.write("\n")
    print("files:", len(files))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
