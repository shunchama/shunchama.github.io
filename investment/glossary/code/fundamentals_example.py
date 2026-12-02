from fundamentals import Company, ratios, gordon, dcf_equity_per_share, cagr

c = Company()
r = ratios(c)
pct = {"売上総利益率", "営業利益率", "純利益率", "ROE", "ROA", "ROIC", "ROE(デュポン)", "自己資本比率", "流動比率", "当座比率",
       "増収率", "売上のCAGR(5年)", "営業CFマージン", "益利回り", "FCF利回り", "配当利回り", "配当性向", "安全余裕率",
       "株主資本コスト(CAPM)", "WACC"}
for k, v in r.items():
    print(f"{k:20s} {v:10.1%}" if k in pct else f"{k:20s} {v:10.2f}")

# 整合性チェック（手計算と一致）
assert abs(r["ROE"] - r["ROE(デュポン)"]) < 1e-12              # ROE ＝ 純利益率 × 総資産回転率 × 財務レバレッジ
assert abs(r["PBR"] - r["ROE"] * r["PER"]) < 1e-9              # PBR ＝ ROE × PER
assert abs(r["PER"] * r["益利回り"] - 1) < 1e-12               # PER の逆数が 益利回り
print("checks ok")

print()
print("ゴードン成長モデル 来期配当20円・要求収益率7%・成長率3% →", gordon(20, 0.07, 0.03), "円")
ev, per_share = dcf_equity_per_share(fcf_next=50 * 1.02, wacc=0.06, g=0.02, net_debt=r["純有利子負債"], shares=c.shares)
print(f"簡易DCF 来期FCF51億円・WACC6%・成長率2% → 企業価値 {ev:.0f}億円、1株あたり {per_share:.0f}円（現在の株価 {c.price:.0f}円）")
print("72の法則：72÷年利5% =", 72 / 5, "年")
