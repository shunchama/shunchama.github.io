"""ファンダメンタル指標の計算式（仮のA社の決算数字で確認する）。金額の単位は億円。"""
from dataclasses import dataclass


@dataclass
class Company:
    # --- 損益計算書（1年間） ---
    sales: float = 1000.0            # 売上高
    cogs: float = 600.0              # 売上原価
    sga: float = 300.0               # 販売費及び一般管理費
    interest_expense: float = 10.0   # 支払利息
    non_op_income: float = 5.0       # 営業外収益
    non_op_expense: float = 15.0     # 営業外費用（支払利息を含む）
    tax_rate: float = 0.30           # 実効税率
    depreciation: float = 40.0       # 減価償却費
    # --- 貸借対照表（期末） ---
    current_assets: float = 500.0
    cash: float = 150.0
    receivables: float = 200.0       # 売上債権
    inventory: float = 120.0         # 棚卸資産
    total_assets: float = 1200.0
    current_liabilities: float = 300.0
    payables: float = 100.0          # 仕入債務
    interest_bearing_debt: float = 300.0
    equity: float = 600.0            # 自己資本（純資産）
    retained_earnings: float = 300.0
    # --- キャッシュフロー ---
    operating_cf: float = 110.0
    capex: float = 60.0
    # --- 株式 ---
    shares: float = 1.0              # 発行済株式数（億株）
    price: float = 945.0             # 株価（円）
    dividend_per_share: float = 19.0 # 1株配当（円）
    # --- 過去 ---
    sales_prev: float = 900.0        # 前期の売上高
    sales_5y_ago: float = 600.0      # 5年前の売上高
    eps_growth: float = 0.10         # EPSの成長率（予想）


def ratios(c: Company) -> dict:
    r = {}
    gross = c.sales - c.cogs
    op = gross - c.sga
    ordinary = op + c.non_op_income - c.non_op_expense
    net = ordinary * (1 - c.tax_rate)
    r["売上総利益"], r["営業利益"], r["経常利益"], r["純利益"] = gross, op, ordinary, net
    # 収益性
    r["売上総利益率"] = gross / c.sales
    r["営業利益率"] = op / c.sales
    r["純利益率"] = net / c.sales
    r["ROE"] = net / c.equity
    r["ROA"] = net / c.total_assets
    nopat = op * (1 - c.tax_rate)
    invested = c.equity + c.interest_bearing_debt
    r["NOPAT"], r["投下資本"], r["ROIC"] = nopat, invested, nopat / invested
    # デュポン分解
    r["総資産回転率"] = c.sales / c.total_assets
    r["財務レバレッジ"] = c.total_assets / c.equity
    r["ROE(デュポン)"] = r["純利益率"] * r["総資産回転率"] * r["財務レバレッジ"]
    # 効率性
    r["売上債権回転日数"] = c.receivables / c.sales * 365
    r["在庫回転日数"] = c.inventory / c.cogs * 365
    r["仕入債務回転日数"] = c.payables / c.cogs * 365
    r["CCC"] = r["売上債権回転日数"] + r["在庫回転日数"] - r["仕入債務回転日数"]
    # 安全性
    r["自己資本比率"] = c.equity / c.total_assets
    r["流動比率"] = c.current_assets / c.current_liabilities
    r["当座比率"] = (c.cash + c.receivables) / c.current_liabilities
    r["D/Eレシオ"] = c.interest_bearing_debt / c.equity
    r["インタレストカバレッジ"] = op / c.interest_expense
    ebitda = op + c.depreciation
    r["EBITDA"] = ebitda
    net_debt = c.interest_bearing_debt - c.cash
    r["純有利子負債"], r["純有利子負債/EBITDA"] = net_debt, net_debt / ebitda
    # 成長性
    r["増収率"] = c.sales / c.sales_prev - 1
    r["売上のCAGR(5年)"] = (c.sales / c.sales_5y_ago) ** (1 / 5) - 1
    # キャッシュフロー
    fcf = c.operating_cf - c.capex
    r["FCF"], r["営業CFマージン"] = fcf, c.operating_cf / c.sales
    # 株価指標
    eps, bps = net / c.shares, c.equity / c.shares        # 億円÷億株＝円
    mcap = c.price * c.shares                             # 億円
    ev = mcap + net_debt
    r["EPS"], r["BPS"], r["時価総額"], r["EV"] = eps, bps, mcap, ev
    r["PER"], r["PBR"] = c.price / eps, c.price / bps
    r["益利回り"] = eps / c.price
    r["PSR"], r["PCFR"] = mcap / c.sales, mcap / c.operating_cf
    r["EV/EBITDA"] = ev / ebitda
    r["FCF利回り"] = fcf / mcap
    r["PEG"] = r["PER"] / (c.eps_growth * 100)
    r["配当利回り"] = c.dividend_per_share / c.price
    r["配当性向"] = c.dividend_per_share / eps
    # 損益分岐点（変動費率60%・固定費300億円と仮定すると営業利益が100億円と一致）
    var_ratio, fixed = 0.60, 300.0
    cm = 1 - var_ratio
    assert abs(c.sales * cm - fixed - op) < 1e-9
    r["損益分岐点売上高"] = fixed / cm
    r["安全余裕率"] = (c.sales - r["損益分岐点売上高"]) / c.sales
    r["営業レバレッジ(DOL)"] = c.sales * cm / op
    # 資本コスト・EVA
    rf, beta, erp, debt_cost = 0.01, 1.2, 0.05, 0.02
    re = rf + beta * erp
    we = mcap / (mcap + c.interest_bearing_debt)
    wacc = we * re + (1 - we) * debt_cost * (1 - c.tax_rate)
    r["株主資本コスト(CAPM)"], r["WACC"] = re, wacc
    r["EVA"] = nopat - wacc * invested
    # 倒産予測（アルトマンZスコア、米国の製造業・上場企業版）
    x1 = (c.current_assets - c.current_liabilities) / c.total_assets
    x2 = c.retained_earnings / c.total_assets
    x3 = op / c.total_assets
    x4 = mcap / (c.total_assets - c.equity)
    x5 = c.sales / c.total_assets
    r["Zスコア"] = 1.2 * x1 + 1.4 * x2 + 3.3 * x3 + 0.6 * x4 + 1.0 * x5
    return r


def gordon(next_dividend, required_return, growth):
    """配当割引モデル（ゴードン成長モデル）：理論株価＝来期の配当÷(要求収益率−成長率)"""
    return next_dividend / (required_return - growth)


def dcf_equity_per_share(fcf_next, wacc, g, net_debt, shares):
    """簡易DCF（永続成長）：企業価値＝来期のFCF÷(WACC−g)。株主価値＝企業価値−純有利子負債。"""
    ev = fcf_next / (wacc - g)
    return ev, (ev - net_debt) / shares


def cagr(first, last, years):
    return (last / first) ** (1 / years) - 1


def compound(principal, rate, years):
    return principal * (1 + rate) ** years
