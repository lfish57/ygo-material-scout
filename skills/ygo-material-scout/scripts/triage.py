"""对人工/模型核读过的 JSON 列表分流。相对图片路径基于输入文件。"""
import json, sys
from pathlib import Path
from urllib.parse import urlsplit
from collections import Counter

def filled(x):
    return isinstance(x, str) and x.strip() not in {"", "未知", "无", "待核", "待补", "不详", "?"}

def check(row, folder):
    if filled(row.get("exclude")):
        return "排除", row["exclude"]
    if not all(filled(row.get(k)) for k in ("quote","hook","contrast")):
        return "排除", "缺原话、具体姿态或一句可说明的反差"
    if row.get("context") == "成立":
        return "排除", "补全语境后原话成立"
    if row.get("context") != "仍有反差" or not filled(row.get("counter")):
        return "复核", "缺反方核查或原话存在合理解释"
    if row.get("kind") not in ("规则","推论","反转") or not filled(row.get("basis")):
        return "复核", "缺判断类型或可回查依据"
    if row["kind"]=="规则" and not filled(row.get("format")):
        return "复核", "缺规则版本和时间"
    url=urlsplit(str(row.get("url","")))
    if url.scheme!="https" or not url.hostname or not all(filled(row.get(k)) for k in ("locator","origin")):
        return "补证", "缺出处、原始言论标识或定位"
    if row.get("match") is not True or not filled(row.get("image")):
        return "补证", "缺同一原话截图"
    pic=folder/row["image"]
    if not pic.is_file() or pic.stat().st_size==0:
        return "补证", "截图文件不存在或为空"
    reply=row.get("reply")
    if row["kind"]=="反转" and reply!="直接":
        return "补证", "反转须有直接对话"
    if reply=="直接" and not all(filled(row.get(k)) for k in ("reply_id","dialogue")):
        return "补证", "缺直接回复定位或对话"
    if reply not in ("直接","零回复","未读到","旁支"):
        return "补证", "回复关系未标明"
    return "推荐审查", "只作为选材建议"

def run(rows, folder):
    ranked=[]
    for row in rows:
        lane,why=check(row,folder)
        ranked.append(dict(id=row["id"],lane=lane,reason=why,origin=row.get("origin")))
    seen={}
    for lane in ("推荐审查","补证","复核"):
        for x in ranked:
            if x["lane"]!=lane or not filled(x["origin"]): continue
            key=x["origin"].strip()
            if key in seen:
                x.update(lane="并入",reason="同源："+str(seen[key]))
            else:
                seen[key]=x["id"]
    return dict(counts=dict(Counter(x["lane"] for x in ranked)), rows=ranked)

if __name__=="__main__":
    path=Path(sys.argv[1]).resolve()
    print(json.dumps(run(json.loads(path.read_text(encoding="utf-8-sig")),path.parent),ensure_ascii=False,indent=2))
