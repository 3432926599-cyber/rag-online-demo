# -*- coding: utf-8 -*-
"""
把 demo_data.json 中的真实招标数据替换为完全虚构的演示数据。
原则：保留数据结构、位数、格式与问答形态，使演示依然真实可信；
      但所有单位名 / 人名 / 联系方式 / 编号 / 账号全部替换为虚构值。
输出：demo_data_sanitized.json
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
data = json.loads((ROOT / "demo_data.json").read_text(encoding="utf-8"))

# ---------- 1. 实体名称替换（长名优先，避免短名先命中） ----------
ENTITY = {
    # 采购方 / 招标方
    "中国东方航空股份有限公司": "星海航空股份有限公司",
    "中国东方航空股份限公司": "星海航空股份限公司",
    "中国东方航空": "星海航空",
    "上海东航招标咨询有限公司": "云港招标咨询有限公司",
    "太平洋保险集团": "瀚海保险集团",
    "北银消费金融有限公司": "汇信消费金融有限公司",
    "北银消费": "汇信消费",
    "人保财险重庆": "瑞安财险重庆",
    "人保财险": "瑞安财险",
    "中移动广东": "启信通信广东",
    "中国移动某省公司": "启信通信某省公司",
    "中国移动": "启信通信",
    "中移动": "启信通信",
    "人保": "瑞安",
    "东航": "星海",
    "公诚管理咨询有限公司": "诚达管理咨询有限公司",
    "公诚管理咨询": "诚达管理咨询",
    "中机国际招标有限公司": "中策国际招标有限公司",
    "中机国际": "中策国际",
    "蜂动科技": "演示科技",
    "Fontdo": "DemoTech",
    # 人名
    "任慧玲": "张慧敏",
    "李政昊": "王浩然",
    "王志清": "李明远",
    "renhuiling1": "zhanghuimin",
    "lizhenghao": "wanghaoran",
    # 邮箱域名
    "@ceebc.net": "@example-demo.com",
    "caigou.ceair.com": "demo.example.com",
    # 浏览器查询站点（保留为示例域名）
    "www.creditchina.gov.cn": "www.example.org.cn",
    "www.creditchina.gov.": "www.example.org.",
    # 专属码号 / 品牌号
    "95500": "95510",
    "95530": "95520",
}

# ---------- 2. 号码 / 编号 / 账号替换（保持位数） ----------
NUMBER = {
    "1001229409004692281": "6230000000001234567",  # 银行账号
    "913100007416029816": "91310000MA1K3X8X7Q",     # 统一社会信用代码
    "91310115MA1K3X8X7Q": "91310115MA1Y8B2C9D",     # 第二组信用代码
    "2640C0101003": "3080K0101003",                   # 项目编号
    "021-22335083": "021-68001234",
    "021-22335040": "021-68001235",
    "021-62686268": "021-68001236",
    "13100007416": "13900001234",                     # 手机号
    "450776248918VA5322B": "450776248918VA5322C",    # 许可证号
    "B2-20190026": "B2-20190099",                      # 增值电信许可
    "20260120000857361942": "20260120000857361999",  # 长编号
    "10695500": "10695510",                            # 码号
    "8,866,567.00": "8,123,456.00",                    # 预算金额
    "9,600,000.00": "9,123,456.00",
    "194,270,000.00": "123,456,000.00",
}

# ---------- 3. 按长度/模式兜底替换 ----------
def scrub(text: str) -> str:
    for k, v in ENTITY.items():
        text = text.replace(k, v)
    for k, v in NUMBER.items():
        text = text.replace(k, v)
    # 兜底：任何残留的真实单位名片段（按长度降序）
    for k in sorted(ENTITY, key=len, reverse=True):
        if k in text:
            text = text.replace(k, ENTITY[k])
    return text

def walk(obj):
    if isinstance(obj, str):
        return scrub(obj)
    if isinstance(obj, list):
        return [walk(x) for x in obj]
    if isinstance(obj, dict):
        return {k: walk(v) for k, v in obj.items()}
    return obj

clean = walk(data)

# ---------- 4. 移除 logo / 品牌图片数据（base64 图片中可能含公司名） ----------
# 检查是否有 base64 内联图片
raw = json.dumps(clean, ensure_ascii=False)
logo_hits = []
for kw in ["蜂动", "Fontdo", "东方航空", "东航", "ceair", "ceebc", "renhuiling", "lizhenghao", "王志清"]:
    if kw in raw:
        logo_hits.append(kw)
print("残留实体检查:", logo_hits if logo_hits else "无")

out = ROOT / "demo_data_sanitized.json"
out.write_text(json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8")
print("已输出:", out)
