#!/usr/bin/env python3
"""
dss_project_v — Black Friday Executive DSS (Streamlit Cloud Edition)
"""
import json
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Black Friday Executive DSS",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# إخفاء الهوامش الزيادة في Streamlit عشان الداشبورد يملى الشاشة بالكامل
st.markdown(
    """
    <style>
        .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
        header, footer, #MainMenu {
            visibility: hidden;
            height: 0;
        }
        iframe {
            display: block;
            width: 100%;
            border: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

DEFAULT_PROBLEM = {
    "company": "ABC Private Limited",
    "model_title": "Black Friday 2026",
    "question": "Which product category should receive priority Black Friday inventory and promotional budget?",
    "description": "The decision must balance expected net profit with uncertainty in demand and revenue.",
}

DEFAULT_ALTERNATIVES = [
    {"name": "Footwear",    "revenue": 199.26, "std": 161.85, "orders": 10104, "unit_cost": 115, "fixed_cost": 450000},
    {"name": "Accessories", "revenue": 271.23, "std": 232.98, "orders": 10156, "unit_cost": 155, "fixed_cost": 650000},
    {"name": "Beauty",      "revenue": 137.70, "std": 118.56, "orders": 9984,  "unit_cost": 78,  "fixed_cost": 300000},
    {"name": "Sports",      "revenue": 331.18, "std": 285.04, "orders": 9975,  "unit_cost": 195, "fixed_cost": 850000},
]

DEFAULT_SETTINGS = {
    "iterations": 1000,
    "seed": 42,
    "demand_min": 75,
    "demand_max": 125,
    "p_high": 30,
    "p_moderate": 45,
    "p_low": 25,
    "promo_discount": 0,
}

HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>dss_project_v — Black Friday Executive DSS</title>
<style>
:root{
  --bg:#f5f6f4; --sidebar:#ffffff; --panel:#ffffff; --border:#dde2dc;
  --ink:#18211b; --muted:#5d695f; --faint:#879188;
  --accent:#b87927; --accent-soft:#f5ebdd; --accent-btn:#b87927;
  --green:#247a52; --green-soft:#e6f3eb; --input:#fbfcfb; --row-alt:#fbfcfb;
  --bar-0:#b87927; --bar-1:#247a52; --bar-2:#7d8aa8; --bar-3:#a06a8c;
  --bar-4:#5d8a7a; --bar-5:#8a7a4a; --red:#b3402e; --red-soft:#f7e8e4;
  --shadow:none; --hover:#eef2ee;
  --shadow-hover:0 10px 28px rgba(24,33,27,.10);
}
html[data-theme="dark"]{
  --bg:#101311; --sidebar:#171b18; --panel:#1b211d; --border:#303a33;
  --ink:#f1f4f0; --muted:#a8b2a9; --faint:#7d897f;
  --accent:#e2ae60; --accent-soft:#3a2d1d; --accent-btn:#a8742a;
  --green:#70c79b; --green-soft:#1d382a; --input:#222923; --row-alt:#1e2521;
  --bar-0:#e0a34f; --bar-1:#71b992; --bar-2:#8d9cc8; --bar-3:#c18ea9;
  --bar-4:#7ab8a4; --bar-5:#c8b078; --red:#e08a76; --red-soft:#3d2620;
  --hover:#232b26; --shadow-hover:0 12px 30px rgba(0,0,0,.42);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden}
body{background:var(--bg);color:var(--ink);font-size:18px;line-height:1.45;
  font-family:"Inter","Geist","Segoe UI",-apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;
  -webkit-font-smoothing:antialiased}
/* ---------- Sidebar ---------- */
#sidebar{position:fixed;left:0;top:0;bottom:0;width:268px;height:100vh;
  background:var(--sidebar);border-right:1px solid var(--border);z-index:50;
  display:flex;flex-direction:column;padding:30px 18px 28px;overflow-y:auto}
.logo{font-size:20px;font-weight:700;letter-spacing:.02em;padding:0 10px}
.logo-sub{font-size:12px;font-weight:600;letter-spacing:.14em;color:var(--faint);
  padding:0 10px;margin-top:5px}
.side-div{height:1px;background:var(--border);margin:24px 4px 22px;flex:none}
.side-label{font-size:12px;font-weight:600;letter-spacing:.14em;color:var(--faint);
  padding:0 10px;margin-bottom:12px}
.nav-item{position:relative;width:100%;min-height:46px;border-radius:8px;
  display:flex;align-items:center;gap:16px;padding:10px 14px;cursor:pointer;
  font-size:17px;font-weight:500;color:var(--muted);border:none;background:none;
  text-align:left;font-family:inherit;margin:3px 0}
.nav-item .num{font-size:14px;font-weight:600;width:18px;flex:none}
.nav-item::before{content:"";position:absolute;left:0;top:9px;bottom:9px;width:3px;
  border-radius:2px;background:var(--accent);opacity:0;transform:scaleY(.4)}
.nav-item:hover{background:var(--hover);color:var(--ink);transform:translateX(3px)}
.nav-item.active{background:var(--accent-soft);color:var(--ink);font-weight:600}
.nav-item.active::before{opacity:1;transform:scaleY(1)}
.nav-item.active .num{color:var(--accent)}
.model-name{font-size:17px;font-weight:600;padding:0 10px}
.model-sub{font-size:16px;color:var(--muted);padding:0 10px;margin-top:4px}
#sideFoot{margin-top:auto;padding:26px 10px 0;display:flex;align-items:center;gap:12px}
.avatar-ab{width:36px;height:36px;flex:none;border-radius:50%;background:var(--accent-soft);
  color:var(--accent);font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center}
#sideFoot .who{font-size:13px;font-weight:600;line-height:1.35}
#sideFoot .who span{display:block;font-size:11px;font-weight:400;color:var(--faint)}
/* ---------- Content ---------- */
#content{margin-left:268px;height:100vh;overflow-y:auto;overflow-x:hidden;
  padding:34px 48px 56px;position:relative;background:var(--bg);scroll-behavior:smooth}
.head{display:flex;justify-content:space-between;align-items:flex-start;gap:16px}
.head h1{font-size:28px;font-weight:700;letter-spacing:-.01em}
.head .sub{font-size:14px;color:var(--muted);margin-top:7px}
.head-right{display:flex;align-items:center;gap:10px;padding-top:3px;flex-wrap:wrap}
.live-pill{background:var(--green-soft);color:var(--green);font-size:12px;font-weight:600;
  letter-spacing:.08em;padding:6px 14px;border-radius:12px}
.live-pill::before{content:"●";font-size:10px;margin-right:6px;vertical-align:2px}
.tool-btn{height:36px;padding:0 13px;border-radius:8px;border:1px solid var(--border);
  background:var(--panel);color:var(--ink);font-size:12px;font-weight:600;cursor:pointer;
  font-family:inherit;display:inline-flex;align-items:center;gap:6px}
.tool-btn:hover{border-color:var(--accent);color:var(--accent);background:var(--hover)}
.icon-btn{width:38px;height:38px;border-radius:50%;border:1px solid var(--border);
  background:var(--panel);color:var(--muted);font-size:17px;cursor:pointer;
  display:flex;align-items:center;justify-content:center}
.avatar-a{width:38px;height:38px;border-radius:50%;background:var(--accent-soft);
  color:var(--accent);font-size:14px;font-weight:700;display:flex;align-items:center;justify-content:center}
.eyebrow{font-size:12px;font-weight:600;letter-spacing:.12em;color:var(--muted)}
.eyebrow .accent{color:var(--accent)}
.page-title-row{display:flex;justify-content:space-between;align-items:center;margin-top:10px}
.page-title{font-size:24px;font-weight:700}
.ready-pill{background:var(--accent-soft);color:var(--accent);font-size:12px;font-weight:600;
  letter-spacing:.08em;padding:6px 14px;border-radius:12px}
.panel{background:var(--panel);border:1px solid var(--border);border-radius:10px}
.label{font-size:12px;font-weight:600;letter-spacing:.1em;color:var(--faint);text-transform:uppercase}
.badge{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.08em;
  padding:4px 10px;border-radius:10px;text-transform:uppercase}
.badge-green{background:var(--green-soft);color:var(--green)}
.badge-amber{background:var(--accent-soft);color:var(--accent)}
.badge-red{background:var(--red-soft);color:var(--red)}
/* Executive */
#execEyebrow{margin-top:34px}
.rec-panel{margin-top:16px;padding:26px 28px;display:flex;position:relative;overflow:hidden}
.rec-panel::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:var(--accent)}
.rec-left{flex:1.15}
.rec-right{flex:1;border-left:1px solid var(--border);padding-left:36px;position:relative}
.rec-name{font-size:36px;font-weight:700;color:var(--accent);margin:10px 0 8px}
.rec-note{font-size:14px;color:var(--muted)}
.rec-value{font-size:36px;font-weight:700;margin:10px 0 8px}
.rec-risk{position:absolute;right:0;top:34px}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.metric{padding:20px 22px}
.metric .value{font-size:31px;font-weight:700;margin:10px 0 8px}
.metric .note{font-size:13px;color:var(--green)}
.metric .note.plain{color:var(--muted)}
.sim-panel{margin-top:16px;padding:20px 26px;display:flex;align-items:center;justify-content:space-between;gap:28px;flex-wrap:wrap}
.sim-info{flex:1;min-width:260px}
.sim-info .panel-title{font-size:16px;display:flex;align-items:center;gap:10px}
.sim-ctrl{flex:1.2;min-width:280px;display:flex;align-items:center;gap:18px}
.sim-ctrl input[type=range]{flex:1}
.sim-val{font-size:20px;font-weight:700;color:var(--accent);min-width:58px;text-align:right}
.exec-grid{display:grid;grid-template-columns:minmax(0,1fr) 390px;gap:18px;margin-top:18px}
.chart-panel{padding:22px 26px 16px;min-width:0;overflow:hidden}
.panel-title{font-size:18px;font-weight:700}
.panel-sub{font-size:13px;color:var(--muted);margin-top:5px}
.chart-head{display:flex;justify-content:space-between;align-items:flex-start}
.runs-pill{background:var(--bg);border:1px solid var(--border);color:var(--muted);
  font-size:11px;font-weight:600;letter-spacing:.08em;padding:5px 12px;border-radius:11px}
.donut-wrap{display:flex;align-items:center;gap:44px;margin-top:22px;padding:6px 10px 2px;max-width:100%}
.donut-box{position:relative;width:308px;height:308px;flex:none}
.donut-box svg{width:100%;height:100%;transform:rotate(-90deg)}
.donut-track{fill:none;stroke:var(--border);stroke-width:42;opacity:.45}
.donut-seg{fill:none;stroke-width:42;cursor:pointer;
  transition:stroke-width .25s ease,filter .25s ease,opacity .25s ease;
  animation:donutIn .9s cubic-bezier(.22,.8,.3,1) both}
.donut-seg:hover{stroke-width:50;filter:brightness(1.12)}
@keyframes donutIn{from{opacity:0}to{opacity:1}}
.donut-center{position:absolute;inset:0;display:flex;flex-direction:column;
  align-items:center;justify-content:center;text-align:center;pointer-events:none;padding:0 58px}
.donut-center .dc-label{font-size:11px;font-weight:600;letter-spacing:.12em;
  color:var(--faint);text-transform:uppercase}
.donut-center .dc-name{font-size:25px;font-weight:700;color:var(--accent);margin:7px 0 3px}
.donut-center .dc-share{font-size:30px;font-weight:700;line-height:1.1}
.donut-col{display:flex;flex-direction:column;align-items:center;flex:none}
.donut-value{font-size:19px;font-weight:800;color:var(--ink);margin-top:16px;text-align:center}
.donut-value span{font-size:14px;font-weight:600;color:var(--muted)}
.donut-legend{flex:1;min-width:0;width:100%}
.donut-row{display:flex;align-items:center;gap:13px;padding:15px 12px;border-radius:9px;
  border-bottom:1px solid var(--border);transition:background .2s ease,transform .2s ease}
.donut-row:last-child{border-bottom:none}
.donut-row:hover{background:var(--hover);transform:translateX(3px)}
.donut-dot{width:15px;height:15px;border-radius:4px;flex:none}
.donut-name{font-size:16px;font-weight:600;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.donut-val{font-size:15px;color:var(--muted);white-space:nowrap}
.donut-pct{font-size:17px;font-weight:700;width:74px;text-align:right;white-space:nowrap}
.donut-note{font-size:13px;color:var(--muted);margin-top:14px;line-height:1.55}
.donut-empty{padding:70px 30px;text-align:center;color:var(--muted);font-size:15px}
.rank-panel{padding:22px 26px;min-width:0}
.rank-row{display:flex;align-items:baseline;gap:14px;padding:17px 0 13px;border-bottom:1px solid var(--border);position:relative}
.rank-row:last-child{border-bottom:none}
.rank-num{font-size:13px;font-weight:600;color:var(--faint);width:16px}
.rank-row.first .rank-num{color:var(--accent)}
.rank-name{font-size:16px;font-weight:600;flex:1}
.rank-val{font-size:14px;color:var(--muted)}
.rank-track{position:absolute;left:30px;right:0;bottom:-1px;height:3px;
  background:var(--border);border-radius:2px;opacity:.55}
.rank-bar{position:absolute;left:30px;bottom:-1px;height:3px;border-radius:2px;
  transition:width .7s cubic-bezier(.22,.8,.3,1)}
.method-panel{margin-top:16px;padding:22px 26px}
.method-row{display:flex;align-items:center;gap:18px;margin-top:18px}
.method-row .m-label{font-size:14px;color:var(--muted);width:150px}
.method-row .m-winner{font-size:16px;font-weight:700}
.method-row .spacer{flex:1}
.method-note{font-size:13px;color:var(--muted);margin-top:20px}
.detail-label{margin-top:34px}
.expander{margin-top:14px;padding:20px 24px;display:flex;align-items:center;gap:16px;
  cursor:pointer;font-size:16px;font-weight:500;width:100%;text-align:left;font-family:inherit;color:var(--ink)}
.expander .chev{margin-left:auto;color:var(--faint)}
/* Step tabs */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:30px}
.step{height:50px;border:1px solid var(--border);border-radius:8px;background:var(--panel);
  display:flex;align-items:center;gap:12px;padding:0 16px;font-size:14px;font-weight:500;
  color:var(--muted);cursor:pointer;font-family:inherit;text-align:left}
.step .num{font-weight:600}
.step.active{background:var(--accent-soft);border-color:transparent;color:var(--ink);font-weight:600}
.step.active .num{color:var(--accent)}
.section-eyebrow{margin-top:30px}
.section-title{font-size:29px;font-weight:700;margin-top:10px}
.section-sub{font-size:14px;color:var(--muted);margin-top:7px}
/* Problem */
.problem-panel{margin-top:22px;padding:26px 28px}
.problem-q{font-size:25px;font-weight:700;line-height:1.35;margin:12px 0 10px;max-width:900px}
.problem-input{width:100%;border:1px solid var(--border);border-radius:8px;background:var(--input);
  color:var(--ink);font:inherit;padding:10px 14px;margin-top:8px}
.problem-input:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.problem-q-input{font-size:21px;font-weight:700;line-height:1.4;resize:vertical;min-height:66px}
.problem-desc-input{font-size:14px;color:var(--muted);margin-top:10px}
.two-col{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.info-card{padding:24px 26px}
.info-card h3{font-size:20px;font-weight:700;margin:12px 0 8px}
.info-card p{font-size:14px;color:var(--muted);line-height:1.55;margin-bottom:14px}
.alt-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}
.alt-card{padding:20px 22px;display:flex;gap:16px;align-items:flex-start}
.alt-num{width:30px;height:30px;border-radius:50%;background:var(--accent-soft);color:var(--accent);
  font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none;margin-top:4px}
.alt-card h4{font-size:16px;font-weight:700}
.alt-card p{font-size:13px;color:var(--muted);margin-top:5px}
.alt-title-input{font-size:16px;font-weight:700;border:1px solid transparent;background:transparent;
  color:var(--ink);font-family:inherit;padding:4px 8px;border-radius:6px;width:100%;margin-left:-8px}
.alt-title-input:hover{border-color:var(--border)}
.alt-title-input:focus{outline:none;border-color:var(--accent);background:var(--input)}
.btn{background:var(--accent-btn);color:#fff;border:none;border-radius:8px;
  padding:14px 26px;font-size:16px;font-weight:600;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(1.07)}
.btn:disabled{opacity:.55;cursor:default}
.continue-row{display:flex;justify-content:flex-end;margin-top:44px}
/* Empirical */
.emp-head{display:flex;justify-content:space-between;align-items:flex-end;margin-top:34px;gap:14px;flex-wrap:wrap}
.btn-group{display:flex;gap:10px;align-items:center}
.btn-ghost{background:var(--panel);color:var(--ink);border:1px solid var(--border);
  border-radius:8px;padding:11px 18px;font-size:14px;font-weight:600;cursor:pointer;font-family:inherit}
table{width:100%;border-collapse:collapse}
.data-table{margin-top:18px;overflow:hidden}
.data-table th{font-size:12px;font-weight:600;letter-spacing:.1em;color:var(--faint);
  text-align:left;padding:16px 20px 12px;text-transform:uppercase}
.data-table td{padding:16px 20px;border-top:1px solid var(--border);font-size:15px;vertical-align:middle}
.data-table tr:nth-child(even) td{background:var(--row-alt)}
.data-table .alt-name{font-weight:700}
.cell-input{border:1px solid transparent;background:transparent;color:var(--ink);
  font:inherit;font-size:15px;width:120px;padding:5px 7px;border-radius:6px}
.cell-input:hover{border-color:var(--border)}
.cell-input:focus{outline:none;border-color:var(--accent);background:var(--input)}
.name-input{font-weight:700;width:150px}
.row-del{background:none;border:none;color:var(--faint);font-size:15px;font-weight:600;
  cursor:pointer;width:28px;height:28px;padding:0;border-radius:6px;line-height:1;
  display:inline-flex;align-items:center;justify-content:center;
  transition:color .2s ease,background .2s ease,transform .2s ease}
.row-del:active{transform:scale(.92)}
.row-del:hover{color:var(--red);background:var(--red-soft)}
.table-foot{padding:14px 20px;border-top:1px solid var(--border);font-size:13px;color:var(--muted)}
/* Techniques */
.tech-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:20px}
.tech-card{padding:24px 26px;cursor:pointer}
.tech-head{display:flex;align-items:center;gap:12px}
.check{width:20px;height:20px;border-radius:5px;background:var(--accent-btn);color:#fff;
  display:flex;align-items:center;justify-content:center;font-size:14px;flex:none}
.tech-card.off .check{background:var(--border);color:transparent}
.tech-card.off{opacity:.62}
.tech-head h3{font-size:17px;font-weight:700;flex:1}
.tech-desc{font-size:13px;color:var(--muted);margin:10px 0 22px 32px}
.field-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px 22px}
.field label{display:block;font-size:12px;font-weight:600;letter-spacing:.1em;
  color:var(--faint);text-transform:uppercase;margin-bottom:9px}
.field input[type=number],.field input[type=text]{width:100%;height:46px;border:1px solid var(--border);
  border-radius:7px;background:var(--input);color:var(--ink);font:inherit;font-size:15px;padding:0 14px}
.field input:focus{outline:none;border-color:var(--accent)}
.slider-val{font-size:16px;font-weight:600;margin-bottom:8px}
input[type=range]{-webkit-appearance:none;appearance:none;width:100%;height:5px;border-radius:3px;
  background:var(--border);outline:none;cursor:pointer}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:16px;height:16px;border-radius:50%;
  background:var(--panel);border:2px solid var(--accent);cursor:pointer}
input[type=range]::-moz-range-thumb{width:13px;height:13px;border-radius:50%;
  background:var(--panel);border:2px solid var(--accent);cursor:pointer}
.prob-row{display:grid;grid-template-columns:1fr 240px;align-items:center;gap:16px;margin-bottom:16px}
.prob-row label{font-size:12px;font-weight:600;letter-spacing:.1em;color:var(--faint);text-transform:uppercase}
.prob-input{position:relative}
.prob-input input{width:100%;height:46px;border:1px solid var(--border);border-radius:7px;
  background:var(--input);color:var(--ink);font:inherit;font-size:15px;padding:0 36px 0 14px}
.prob-input span{position:absolute;right:13px;top:50%;transform:translateY(-50%);color:var(--muted);font-size:16px}
.calc-row{display:flex;align-items:center;gap:16px;margin-top:26px;flex-wrap:wrap}
.calc-note{font-size:13px;color:var(--muted)}
.error-text{color:var(--red);font-size:14px;font-weight:600;margin-top:14px;display:none}
/* Detailed calculations */
.calc-tabs{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:22px;
  padding:6px;background:var(--panel);border:1px solid var(--border);border-radius:9px}
.calc-tab{height:44px;border:none;background:none;border-radius:7px;font:inherit;font-size:14px;
  font-weight:500;color:var(--muted);cursor:pointer}
.calc-tab.active{background:var(--accent-soft);color:var(--ink);font-weight:600}
.formula-panel{margin-top:18px;padding:24px 26px}
.formula{font-size:19px;font-weight:700;margin:12px 0 10px}
.formula-sub{font-size:13px;color:var(--muted);line-height:1.6}
.calc-section{margin-top:34px;scroll-margin-top:20px}
.calc-table{margin-top:16px;overflow:hidden}
.calc-table th{font-size:12px;font-weight:600;letter-spacing:.1em;color:var(--faint);
  text-align:right;padding:15px 22px 11px;text-transform:uppercase}
.calc-table th:first-child{text-align:left}
.calc-table td{padding:15px 22px;border-top:1px solid var(--border);font-size:15px;text-align:right}
.calc-table td:first-child{text-align:left;font-weight:600}
.calc-table tr:nth-child(even) td{background:var(--row-alt)}
.neg{color:var(--red)}
.criteria-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:16px}
.criterion{padding:20px 22px}
.criterion .who{font-size:19px;font-weight:700;margin:10px 0 6px}
.criterion .who.accent{color:var(--accent)}
.criterion .val{font-size:18px;font-weight:700}
.criterion .note{font-size:13px;color:var(--muted);margin-top:8px}
.manual-strip{margin-top:20px;background:var(--green-soft);border-radius:10px;padding:20px 24px}
.manual-strip .label{color:var(--green)}
.manual-formula{font-size:17px;font-weight:700;margin-top:9px}
.hidden{display:none!important}

@media print {
  html,body{height:auto!important;overflow:visible!important;background:#fff!important}
  #sidebar,.head-right,.steps,.sim-panel,.expander,.btn,.btn-ghost{display:none!important}
  #content{margin-left:0!important;height:auto!important;overflow:visible!important;padding:10px!important}
  .panel{box-shadow:none!important;break-inside:avoid;margin-bottom:14px}
}
body,#sidebar,#content,.panel,.step,.nav-item,.calc-tab,.btn,.btn-ghost,.tool-btn,.expander,
.icon-btn,.live-pill,.ready-pill,.badge,input,textarea,.data-table td,.calc-table td,.tech-card{
  transition:background-color .28s ease,border-color .28s ease,color .28s ease,
    box-shadow .28s ease,transform .22s ease,filter .22s ease,opacity .28s ease}
.page-anim{animation:pageIn .45s cubic-bezier(.22,.8,.3,1) both}
@keyframes pageIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes livePulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.72)}}
.live-pill::before{display:inline-block;animation:livePulse 1.8s ease-in-out infinite}
.panel:hover{transform:translateY(-2px);box-shadow:var(--shadow-hover);border-color:var(--faint)}
.tech-card:hover{transform:translateY(-3px)}
.btn:hover,.btn-ghost:hover{transform:translateY(-2px);filter:brightness(1.08);
  box-shadow:0 8px 20px rgba(0,0,0,.16)}
.btn:active,.btn-ghost:active,.tool-btn:active,.step:active,.calc-tab:active,.expander:active{transform:translateY(0) scale(.985)}
.step:hover,.calc-tab:hover,.expander:hover{background:var(--hover)}
.step.active:hover,.calc-tab.active:hover{background:var(--accent-soft)}
.icon-btn:hover{transform:rotate(18deg) scale(1.06);color:var(--accent);border-color:var(--accent)}
input:focus-visible,textarea:focus-visible,button:focus-visible{outline:none;
  box-shadow:0 0 0 3px var(--accent-soft),0 0 0 4px var(--accent)}
.field input:focus,.prob-input input:focus,.cell-input:focus{
  border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.data-table tr:hover td,.calc-table tr:hover td{background:var(--hover)}
.rank-row{transition:background-color .25s ease,padding-left .25s ease}
.rank-row:hover{background:var(--hover);padding-left:8px}
input[type=range]::-webkit-slider-thumb{transition:transform .18s ease,box-shadow .18s ease}
input[type=range]:hover::-webkit-slider-thumb{transform:scale(1.25);
  box-shadow:0 0 0 5px var(--accent-soft)}

@media (max-width:1600px){
  .donut-wrap{gap:28px}
  .donut-box{width:280px;height:280px}
}
@media (max-width:1450px){
  .exec-grid{grid-template-columns:minmax(0,1fr) 340px}
  .donut-wrap{flex-direction:column;gap:8px}
  .donut-legend{width:100%}
}
@media (max-width:1250px){
  .exec-grid{grid-template-columns:minmax(0,1fr)}
  .metrics{grid-template-columns:repeat(2,1fr)}
  .criteria-grid{grid-template-columns:repeat(2,1fr)}
}
@media (max-width:1050px){
  #sidebar{width:224px}
  #content{margin-left:224px;padding:28px}
  .two-col,.tech-grid,.alt-grid{grid-template-columns:1fr}
  .steps{grid-template-columns:repeat(2,1fr)}
  .calc-tabs{grid-template-columns:repeat(3,1fr)}
  .rec-panel{flex-direction:column;gap:20px}
  .rec-right{border-left:none;border-top:1px solid var(--border);padding-left:0;padding-top:20px}
  .rec-risk{position:static;display:inline-block;margin-top:12px}
  .prob-row{grid-template-columns:1fr 200px}
}
@media (max-width:820px){
  #sidebar{width:196px;padding:24px 12px 22px}
  #content{margin-left:196px;padding:22px 18px 32px}
  .head{flex-wrap:wrap;gap:14px}
  .metrics{grid-template-columns:1fr}
  .donut-box{width:min(280px,72vw);height:auto;aspect-ratio:1}
  .donut-center{padding:0 44px}
  .donut-center .dc-name{font-size:21px}
  .donut-center .dc-share{font-size:25px}
  .donut-row{gap:8px;padding:13px 4px}
  .donut-name{font-size:14px}
  .donut-val{font-size:13px}
  .donut-pct{font-size:15px;width:58px}
  .data-table,.calc-table{overflow-x:auto}
  .data-table table,.calc-table table{min-width:760px}
  .field-grid{grid-template-columns:1fr}
  .prob-row{grid-template-columns:1fr}
  .method-row{flex-wrap:wrap}
  .method-row .m-label{width:auto}
}
</style>
</head>
<body>
<aside id="sidebar"></aside>
<main id="content"></main>
<script>
"use strict";
const DEFAULTS = __DEFAULTS_JSON__;
const STATES = [["High", 1.25], ["Moderate", 1.00], ["Low", 0.75]];

const state = {
  page: "executive",
  theme: "light",
  problem: Object.assign({}, DEFAULTS.problem),
  alternatives: JSON.parse(JSON.stringify(DEFAULTS.alternatives)),
  settings: Object.assign({}, DEFAULTS.settings),
  techniques: { mc: true, da: true },
  results: null,
  baselineWinner: null,
  calcTab: "monte-carlo",
};

const NAV = [
  ["executive", "▦", "Executive overview"],
  ["problem", "01", "Problem definition"],
  ["empirical", "02", "Empirical data"],
  ["techniques", "03", "Decision techniques"],
  ["calculations", "04", "Results & recommendation"],
];
const HEADERS = {
  executive: ["Executive overview", "A decision briefing for Black Friday inventory and promotional allocation."],
  problem: ["Problem definition", "Frame the business decision before entering assumptions or running the analysis."],
  empirical: ["Empirical data", "Edit the financial assumptions used by both decision techniques."],
  techniques: ["Decision techniques", "Configure the methods and assumptions used to evaluate each alternative."],
  calculations: ["Detailed calculations", "Inspect how Monte Carlo and decision-analysis outputs are calculated and verified."],
};

const $ = (s, el) => (el || document).querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const money = v => (v < 0 ? "-$" : "$") + Math.abs(Math.round(v)).toLocaleString("en-US");
const moneyK = v => (v < 0 ? "-$" : "$") + (Math.abs(v) / 1000).toFixed(1) + "K";
const num = v => Math.round(v).toLocaleString("en-US");
const barColor = i => "var(--bar-" + (i % 6) + ")";

function companyInitials(name) {
  const words = String(name || "").trim().split(/\s+/).filter(Boolean);
  if (!words.length) return "CO";
  if (words.length === 1) return words[0].slice(0, 2).toUpperCase();
  return (words[0][0] + words[1][0]).toUpperCase();
}

/* ---------------- Pure-JS Calculation Engine ---------------- */
function mulberry32(seed) {
  let a = seed >>> 0;
  return function() {
    a |= 0;
    a = (a + 0x6D2B79F5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function makeNormal(rng) {
  let spare = null;
  return function(mean, std) {
    if (spare !== null) {
      const val = spare;
      spare = null;
      return mean + std * val;
    }
    let u, v, s;
    do {
      u = rng() * 2 - 1;
      v = rng() * 2 - 1;
      s = u * u + v * v;
    } while (s >= 1 || s === 0);
    const mul = Math.sqrt(-2.0 * Math.log(s) / s);
    spare = v * mul;
    return mean + std * (u * mul);
  };
}

function percentile(sortedVals, q) {
  if (!sortedVals.length) return 0.0;
  const pos = (sortedVals.length - 1) * (q / 100.0);
  const lo = Math.floor(pos), hi = Math.ceil(pos);
  if (lo === hi) return sortedVals[lo];
  return sortedVals[lo] + (sortedVals[hi] - sortedVals[lo]) * (pos - lo);
}

function runMonteCarlo(alternatives, iterations, seed, demandMinPct, demandMaxPct, discountFactor) {
  const rng = mulberry32(seed);
  const randNormal = makeNormal(rng);
  const results = [];

  for (const alt of alternatives) {
    const effRev = alt.revenue * discountFactor;
    const effStd = alt.std * discountFactor;
    const profits = new Float64Array(iterations);
    const firstFive = [];
    let sumProfit = 0;
    let lossCount = 0;

    for (let i = 0; i < iterations; i++) {
      const simRev = randNormal(effRev, effStd / 10.0);
      const simOrd = (demandMinPct + rng() * (demandMaxPct - demandMinPct)) * alt.orders;
      const p = (simRev - alt.unit_cost) * simOrd - alt.fixed_cost;
      profits[i] = p;
      sumProfit += p;
      if (p < 0) lossCount++;
      if (i < 5) {
        firstFive.push({
          trial: i + 1,
          revenue: Math.round(simRev * 100) / 100,
          orders: Math.round(simOrd),
          unit_cost: alt.unit_cost,
          fixed_cost: alt.fixed_cost,
          profit: Math.round(p * 100) / 100,
        });
      }
    }

    const expected = sumProfit / iterations;
    let sqDiffSum = 0;
    for (let i = 0; i < iterations; i++) {
      const d = profits[i] - expected;
      sqDiffSum += d * d;
    }
    const volatility = Math.sqrt(sqDiffSum / iterations);
    const sorted = Array.from(profits).sort((a, b) => a - b);

    results.push({
      name: alt.name,
      expected: Math.round(expected * 100) / 100,
      volatility: Math.round(volatility * 100) / 100,
      var5: Math.round(percentile(sorted, 5) * 100) / 100,
      loss_probability: Math.round((lossCount / iterations) * 10000) / 100,
      p5: Math.round(percentile(sorted, 5) * 100) / 100,
      p95: Math.round(percentile(sorted, 95) * 100) / 100,
      min: Math.round(sorted[0] * 100) / 100,
      max: Math.round(sorted[sorted.length - 1] * 100) / 100,
      first_five: firstFive,
    });
  }
  return results;
}

function runDecisionAnalysis(alternatives, probabilities, discountFactor) {
  const payoff = {};
  for (const alt of alternatives) {
    const margin = (alt.revenue * discountFactor) - alt.unit_cost;
    payoff[alt.name] = STATES.map(([, mult]) =>
      Math.round((margin * (alt.orders * mult) - alt.fixed_cost) * 100) / 100
    );
  }
  const bestPerState = STATES.map((_, j) =>
    Math.max(...Object.keys(payoff).map(name => payoff[name][j]))
  );
  const regret = {};
  for (const name of Object.keys(payoff)) {
    regret[name] = STATES.map((_, j) =>
      Math.round((bestPerState[j] - payoff[name][j]) * 100) / 100
    );
  }
  const criteria = {};
  for (const name of Object.keys(payoff)) {
    const emv = payoff[name].reduce((acc, val, j) => acc + val * probabilities[j], 0);
    criteria[name] = {
      maximax: Math.max(...payoff[name]),
      maximin: Math.min(...payoff[name]),
      max_regret: Math.max(...regret[name]),
      emv: Math.round(emv * 100) / 100,
    };
  }
  const names = Object.keys(criteria);
  const winners = {
    maximax: names.reduce((a, b) => criteria[a].maximax >= criteria[b].maximax ? a : b),
    maximin: names.reduce((a, b) => criteria[a].maximin >= criteria[b].maximin ? a : b),
    minimax_regret: names.reduce((a, b) => criteria[a].max_regret <= criteria[b].max_regret ? a : b),
    emv: names.reduce((a, b) => criteria[a].emv >= criteria[b].emv ? a : b),
  };
  return { payoff, regret, criteria, winners };
}

async function calculate() {
  const cleaned = [], seen = new Set();
  for (const alt of state.alternatives) {
    const name = String(alt.name || "").trim();
    if (!name) throw new Error("Alternative names cannot be empty.");
    if (seen.has(name)) throw new Error("Alternative names must be unique.");
    seen.add(name);
    const row = { name };
    for (const key of ["revenue", "std", "orders", "unit_cost", "fixed_cost"]) {
      const v = Number(alt[key]);
      if (!Number.isFinite(v)) throw new Error(`All numeric cells must contain valid numbers (${name}).`);
      row[key] = v;
    }
    if (row.orders < 0) throw new Error("Baseline Orders cannot be negative.");
    if (row.std < 0) throw new Error("Risk / Std Dev cannot be negative.");
    cleaned.push(row);
  }
  if (!cleaned.length) throw new Error("At least one alternative is required.");

  const s = state.settings;
  const iterations = Math.max(10, Math.min(200000, parseInt(s.iterations, 10) || 1000));
  const seed = parseInt(s.seed, 10) || 42;
  const demandMin = Number(s.demand_min) / 100.0;
  const demandMax = Number(s.demand_max) / 100.0;
  if (demandMin >= demandMax) throw new Error("Minimum demand must be lower than maximum demand.");

  const probs = [Number(s.p_high) / 100.0, Number(s.p_moderate) / 100.0, Number(s.p_low) / 100.0];
  if (Math.abs(probs.reduce((a, b) => a + b, 0) - 1.0) > 1e-9) {
    throw new Error("State probabilities must total 100%.");
  }

  const promoDiscount = Math.max(0.0, Math.min(80.0, Number(s.promo_discount || 0)));
  const discountFactor = 1.0 - (promoDiscount / 100.0);

  const mc = runMonteCarlo(cleaned, iterations, seed, demandMin, demandMax, discountFactor);
  const ranking = [...mc].sort((a, b) => b.expected - a.expected);
  ranking.forEach((row, i) => { row.rank = i + 1; });

  const { payoff, regret, criteria, winners } = runDecisionAnalysis(cleaned, probs, discountFactor);

  state.results = {
    alternatives: cleaned,
    settings: { ...s, iterations, seed, promo_discount: promoDiscount },
    monte_carlo: mc,
    ranking: ranking.map(r => ({ rank: r.rank, name: r.name, expected: r.expected })),
    recommended: ranking[0].name,
    payoff,
    regret,
    criteria,
    winners,
  };
  if (!state.baselineWinner) state.baselineWinner = state.results.recommended;
  return state.results;
}

function mcOf(name) { return state.results.monte_carlo.find(r => r.name === name); }
function altIndex(name) { return state.alternatives.findIndex(a => a.name === name); }

/* ---------------- Reset & Export Actions ---------------- */
async function resetDefaults() {
  state.problem = Object.assign({}, DEFAULTS.problem);
  state.alternatives = JSON.parse(JSON.stringify(DEFAULTS.alternatives));
  state.settings = Object.assign({}, DEFAULTS.settings);
  state.techniques = { mc: true, da: true };
  state.baselineWinner = null;
  await calculate();
  render();
}

function exportCSV() {
  if (!state.results) return;
  const r = state.results, p = state.problem, s = state.settings;
  const lines = [
    ["BLACK FRIDAY EXECUTIVE DSS - DECISION SUMMARY"],
    ["Organization", p.company],
    ["Decision Model", p.model_title],
    ["Business Problem", `"${p.question.replace(/"/g, '""')}"`],
    ["Recommended Alternative", r.recommended],
    ["Promo Discount Applied (%)", s.promo_discount || 0],
    ["Monte Carlo Iterations", s.iterations],
    ["Random Seed", s.seed],
    [],
    ["RANKING & EVALUATION SUMMARY"],
    ["Rank", "Alternative", "Expected Net Profit (MC)", "Loss Probability (%)", "Volatility (Std Dev)", "Payoff High", "Payoff Moderate", "Payoff Low", "Max Regret", "EMV"]
  ];
  r.ranking.forEach(row => {
    const m = mcOf(row.name);
    const pay = r.payoff[row.name];
    const crit = r.criteria[row.name];
    lines.push([
      row.rank, row.name, m.expected, m.loss_probability, m.volatility,
      pay[0], pay[1], pay[2], crit.max_regret, crit.emv
    ]);
  });
  lines.push([], ["DECISION CRITERIA WINNERS"]);
  lines.push(["Maximax", r.winners.maximax]);
  lines.push(["Maximin", r.winners.maximin]);
  lines.push(["Minimax Regret", r.winners.minimax_regret]);
  lines.push(["EMV", r.winners.emv]);

  const csvContent = lines.map(e => e.join(",")).join("\n");
  const blob = new Blob([csvContent], { type: "text/csv;charset=utf-8;" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "dss_decision_summary.csv";
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

function renderSidebar() {
  const p = state.problem;
  const items = NAV.map(([page, numLabel, label]) =>
    `<button class="nav-item ${state.page === page ? "active" : ""}"
       onclick="go('${page}')"><span class="num">${numLabel}</span>${label}</button>`).join("");
  $("#sidebar").innerHTML = `
    <div class="logo">◆&nbsp; BLACKFRIDAY</div>
    <div class="logo-sub">DECISION INTELLIGENCE</div>
    <div class="side-div"></div>
    <div class="side-label">WORKSPACE</div>
    <nav>${items}</nav>
    <div class="side-div"></div>
    <div class="side-label">DECISION MODEL</div>
    <div class="model-name">${esc(p.model_title || "Black Friday 2026")}</div>
    <div class="model-sub">${esc(p.company || "ABC Private Limited")}</div>
    <div id="sideFoot"><div class="avatar-ab">${esc(companyInitials(p.company))}</div>
      <div class="who">${esc(p.company || "ABC Private Limited")}<span>Executive workspace</span></div></div>`;
}
function headerHTML() {
  const [title, sub] = HEADERS[state.page];
  return `<div class="head"><div><h1>${title}</h1><div class="sub">${sub}</div></div>
    <div class="head-right">
      <button class="tool-btn" onclick="exportCSV()" title="Download CSV report">⬇ Export CSV</button>
      <button class="tool-btn" onclick="window.print()" title="Print or Save as PDF">🖨 Print / PDF</button>
      <button class="tool-btn" onclick="resetDefaults()" title="Reset all inputs to defaults">↺ Reset</button>
      <span class="live-pill">LIVE MODEL</span>
      <button class="icon-btn" title="Toggle theme" onclick="toggleTheme()">${state.theme === "light" ? "☼" : "☾"}</button>
      <div class="avatar-a">${esc(companyInitials(state.problem.company)[0] || "A")}</div>
    </div></div>`;
}
function stepsHTML(active) {
  const steps = [["problem","01","Problem"],["empirical","02","Data input"],
                 ["techniques","03","Techniques"],["calculations","04","Results"]];
  return `<div class="steps">` + steps.map(([page, n, label]) =>
    `<button class="step ${active === page ? "active" : ""}" onclick="go('${page}')">
       <span class="num">${n}</span>${label}</button>`).join("") + `</div>`;
}

/* ---------------- Sensitivity Simulator Handler ---------------- */
let simTimer = null;
function onSimDiscount(val) {
  const disc = parseInt(val, 10) || 0;
  state.settings.promo_discount = disc;
  const valEl = $("#simDiscVal");
  if (valEl) valEl.textContent = disc + "%";
  const sliderEl = $("#simDiscSlider");
  if (sliderEl) sliderFill(sliderEl);

  clearTimeout(simTimer);
  simTimer = setTimeout(async () => {
    try {
      await calculate();
      render(false);
    } catch (e) {}
  }, 80);
}

/* ---------------- Executive Overview ---------------- */
function executiveHTML() {
  const r = state.results, rec = mcOf(r.recommended);
  const emv = r.criteria[r.winners.emv].emv;
  const agree = r.recommended === r.winners.emv;
  const riskLabel = rec.loss_probability < 5 ? "LOW DOWNSIDE RISK"
    : rec.loss_probability < 15 ? "MODERATE DOWNSIDE RISK" : "HIGH DOWNSIDE RISK";
  const disc = state.settings.promo_discount || 0;
  const shifted = state.baselineWinner && r.recommended !== state.baselineWinner;

  const donutRows = r.ranking.map(row => {
    const i = altIndex(row.name), m = mcOf(row.name);
    return {name: row.name, i, expected: m.expected, loss: m.loss_probability};
  });
  const donutTotal = donutRows.reduce((sum, d) => sum + Math.max(d.expected, 0), 0);
  const donutExcluded = donutRows.filter(d => d.expected <= 0);
  const CIRC = 2 * Math.PI * 104;
  let donutStart = 0;
  const donutSegs = donutTotal > 0 ? donutRows.filter(d => d.expected > 0).map(d => {
    const share = d.expected / donutTotal;
    const len = Math.max(share * CIRC - 3, 1);
    const seg = `<circle class="donut-seg" cx="154" cy="154" r="104"
      stroke="${barColor(d.i)}" stroke-dasharray="${len} ${CIRC - len}"
      stroke-dashoffset="${-donutStart}" style="animation-delay:${donutStart / CIRC * 350}ms">
      <title>${esc(d.name)} — ${money(d.expected)} · ${(share * 100).toFixed(1)}% of total expected profit · Loss probability ${d.loss.toFixed(1)}%</title></circle>`;
    donutStart += share * CIRC;
    return seg;
  }).join("") : "";
  const recShare = donutTotal > 0 ? Math.max(rec.expected, 0) / donutTotal * 100 : 0;
  const donutLegend = donutRows.map(d => {
    const share = donutTotal > 0 && d.expected > 0 ? d.expected / donutTotal * 100 : null;
    return `<div class="donut-row" title="${esc(d.name)} — Expected ${money(d.expected)} · Loss probability ${d.loss.toFixed(1)}%">
      <span class="donut-dot" style="background:${barColor(d.i)}"></span>
      <span class="donut-name">${esc(d.name)}</span>
      <span class="donut-val ${d.expected < 0 ? "neg" : ""}">${money(d.expected)}</span>
      <span class="donut-pct">${share === null ? "—" : share.toFixed(1) + "%"}</span></div>`;
  }).join("");
  const donutHTML = donutTotal > 0 ? `
    <div class="donut-wrap">
      <div class="donut-col"><div class="donut-box">
        <svg viewBox="0 0 308 308" role="img" aria-label="Donut chart of expected profit share by alternative">
          <circle class="donut-track" cx="154" cy="154" r="104"></circle>${donutSegs}
        </svg>
        <div class="donut-center">
          <div class="dc-label">Recommended</div>
          <div class="dc-name" style="color:${barColor(altIndex(r.recommended))}">${esc(r.recommended)}</div>
          <div class="dc-share">${recShare.toFixed(1)}%</div>
        </div>
      </div>
      <div class="donut-value">${money(rec.expected)} <span>expected profit</span></div></div>
      <div class="donut-legend">${donutLegend}
        <div class="donut-note">Each slice is the alternative's share of the total expected net profit (${money(donutTotal)}) across all alternatives, from the current Monte Carlo results.${donutExcluded.length ? ` Alternatives with non-positive expected profit (${donutExcluded.map(d => esc(d.name)).join(", ")}) are listed but excluded from the slices.` : ""}</div>
      </div>
    </div>` : `<div class="donut-empty">No alternative has a positive expected net profit under the current inputs, so there is no profit share to display.</div>`;
  const ranking = r.ranking.map((row, i) => {
    const w = r.ranking[0].expected > 0 ? Math.max(0, Math.min(100, row.expected / r.ranking[0].expected * 100)) : 0;
    return `<div class="rank-row ${i === 0 ? "first" : ""}">
      <span class="rank-num">${String(row.rank).padStart(2, "0")}</span>
      <span class="rank-name">${esc(row.name)}</span>
      <span class="rank-val">${money(row.expected)}</span>
      <div class="rank-track"></div>
      <div class="rank-bar" style="width:calc((100% - 30px) * ${w / 100});background:${barColor(altIndex(row.name))}"></div>
    </div>`;
  }).join("");
  const methodRows = [];
  if (state.techniques.mc) methodRows.push(
    `<div class="method-row"><span class="m-label">Monte Carlo</span>
     <span class="m-winner">${esc(r.recommended)}</span>
     ${state.techniques.da ? `<span class="badge ${agree ? "badge-green" : "badge-red"}">${agree ? "AGREEMENT" : "DISAGREEMENT"}</span>` : ""}
     <span class="spacer"></span></div>`);
  if (state.techniques.da) methodRows.push(
    `<div class="method-row"><span class="m-label">Decision Analysis · EMV</span>
     <span class="m-winner">${esc(r.winners.emv)}</span>
     ${state.techniques.mc ? `<span class="badge ${agree ? "badge-amber" : "badge-red"}">${agree ? "AGREEMENT" : "DISAGREEMENT"}</span>` : ""}
     <span class="spacer"></span></div>`);
  const methodNote = state.techniques.mc && state.techniques.da
    ? (agree
      ? `Both methods identify ${esc(r.recommended)} as the leading alternative under the current inputs; Monte Carlo models uncertainty while EMV weights defined market states.`
      : `The methods disagree under the current inputs: Monte Carlo leads with ${esc(r.recommended)}, while EMV leads with ${esc(r.winners.emv)}. Review the detailed calculations before allocating.`)
    : "Enable both techniques on the Decision techniques page to compare the methods.";
  return `
  <div class="eyebrow" id="execEyebrow">DECISION CYCLE&nbsp;&nbsp;/&nbsp;&nbsp;${esc(state.problem.model_title.toUpperCase())}</div>
  <div class="page-title-row"><div class="page-title">Allocation recommendation</div>
    <span class="ready-pill">READY TO REVIEW</span></div>
  <div class="panel rec-panel">
    <div class="rec-left"><div class="label">Recommended alternative</div>
      <div class="rec-name">${esc(r.recommended)}</div>
      <div class="rec-note">Highest expected net profit across ${num(state.settings.iterations)} Monte Carlo trials${disc > 0 ? ` (with ${disc}% promo discount)` : ""}.</div></div>
    <div class="rec-right"><div class="label">Expected net profit</div>
      <div class="rec-value">${money(rec.expected)}</div>
      <div class="rec-note">Monte Carlo · ${num(state.settings.iterations)} iterations</div>
      <span class="badge ${rec.loss_probability < 5 ? "badge-green" : rec.loss_probability < 15 ? "badge-amber" : "badge-red"} rec-risk">${riskLabel}</span></div>
  </div>

  <div class="panel sim-panel">
    <div class="sim-info">
      <div class="panel-title">Sensitivity Analysis · What-If Promo Discount
        <span class="badge ${shifted ? "badge-amber" : "badge-green"}">${shifted ? "DECISION SHIFTED TO " + esc(r.recommended) : "DECISION ROBUST"}</span>
      </div>
      <div class="panel-sub">Simulate an additional Black Friday price discount across all categories to test decision stability.</div>
    </div>
    <div class="sim-ctrl">
      <input type="range" id="simDiscSlider" min="0" max="40" step="1" value="${disc}" oninput="onSimDiscount(this.value)">
      <div class="sim-val" id="simDiscVal">${disc}%</div>
    </div>
  </div>

  <div class="metrics">
    <div class="panel metric"><div class="label">Expected net profit</div>
      <div class="value">${moneyK(rec.expected)}</div>
      <div class="note">Monte Carlo · ${num(state.settings.iterations)} iterations</div></div>
    <div class="panel metric"><div class="label">Loss probability</div>
      <div class="value">${rec.loss_probability.toFixed(1)}%</div>
      <div class="note">Monte Carlo downside risk</div></div>
    <div class="panel metric"><div class="label">Profit volatility</div>
      <div class="value">${moneyK(rec.volatility)}</div>
      <div class="note plain">Standard deviation</div></div>
    <div class="panel metric"><div class="label">Expected monetary value</div>
      <div class="value">${moneyK(emv)}</div>
      <div class="note">Decision Analysis</div></div>
  </div>
  <div class="exec-grid">
    <div class="panel chart-panel">
      <div class="chart-head"><div><div class="panel-title">Expected profit share by alternative</div>
        <div class="panel-sub">Monte Carlo simulation · Share of total expected net profit (USD)</div></div>
        <span class="runs-pill">${num(state.settings.iterations)} RUNS</span></div>
      ${donutHTML}
    </div>
    <div class="panel rank-panel">
      <div class="panel-title">Alternative ranking</div>
      <div class="panel-sub">Ranked by expected net profit</div>
      <div style="margin-top:8px">${ranking}</div>
    </div>
  </div>
  <div class="panel method-panel">
    <div class="panel-title">Method comparison</div>
    ${methodRows.join("")}
    <div class="method-note">${methodNote}</div>
  </div>
  <div class="eyebrow detail-label">DETAILED CALCULATIONS &amp; VERIFICATION</div>
  <button class="panel expander" onclick="go('calculations')">
    <span style="color:var(--accent);font-weight:700">+</span>
    View detailed results, payoff &amp; regret matrices, equations and manual verification
    <span class="chev">⌄</span></button>`;
}

/* ---------------- Problem Definition ---------------- */
function problemHTML() {
  const p = state.problem;
  const cards = state.alternatives.map((alt, i) => `
    <div class="panel alt-card"><div class="alt-num">${String(i + 1).padStart(2, "0")}</div>
      <div style="flex:1">
        <input class="alt-title-input" value="${esc(alt.name)}"
          onchange="editAlt(${i},'name',this.value); render(false);" title="Edit alternative name">
        <p>${esc(alt.name)} inventory and promotion</p>
      </div></div>`).join("");
  return `${stepsHTML("problem")}
  <div class="eyebrow section-eyebrow"><span class="accent">01</span>&nbsp;&nbsp;/&nbsp;&nbsp;DECISION CONTEXT</div>
  <div class="section-title">Define the decision before the analysis</div>
  <div class="section-sub">Frame the business challenge, clarify the objective, and identify the available choices.</div>

  <div class="two-col" style="margin-top:22px">
    <div class="panel info-card">
      <div class="label">Organization / Company Name</div>
      <input type="text" class="problem-input" style="font-size:18px;font-weight:700;height:48px"
        value="${esc(p.company)}" oninput="editProblem('company', this.value)">
    </div>
    <div class="panel info-card">
      <div class="label">Decision Cycle / Model Title</div>
      <input type="text" class="problem-input" style="font-size:18px;font-weight:700;height:48px"
        value="${esc(p.model_title)}" oninput="editProblem('model_title', this.value)">
    </div>
  </div>

  <div class="panel problem-panel"><div class="label">Business problem statement</div>
    <textarea class="problem-input problem-q-input" rows="2"
      oninput="editProblem('question', this.value)">${esc(p.question)}</textarea>
    <input type="text" class="problem-input problem-desc-input"
      value="${esc(p.description)}" oninput="editProblem('description', this.value)"></div>

  <div class="two-col">
    <div class="panel info-card"><div class="label">Primary objective</div>
      <h3>Maximize expected net profit</h3>
      <p>Select the alternative with the strongest financial outcome after unit and fixed costs.</p>
      <span class="badge badge-green">PROFIT-FOCUSED</span></div>
    <div class="panel info-card"><div class="label">Risk consideration</div>
      <h3>Account for uncertain outcomes</h3>
      <p>Demand may shift above or below baseline, while revenue per order varies across trials.</p>
      <span class="badge badge-amber">UNCERTAINTY-AWARE</span></div>
  </div>
  <div class="emp-head" style="margin-top:36px">
    <div>
      <div class="section-title" style="font-size:23px;margin-top:0">Decision alternatives (${state.alternatives.length})</div>
      <div class="section-sub">${state.alternatives.length === 4 ? "Four" : state.alternatives.length} product categories are evaluated using the same financial framework. Click any name to edit.</div>
    </div>
    <button class="btn-ghost" onclick="addAlt()">+&nbsp; Add alternative</button>
  </div>
  <div class="alt-grid">${cards}</div>
  <div class="continue-row"><button class="btn" onclick="go('empirical')">Continue to data input&nbsp;&nbsp;→</button></div>`;
}
function editProblem(key, value) {
  state.problem[key] = value;
  renderSidebar();
}

/* ---------------- Empirical Data ---------------- */
function empiricalHTML() {
  const rows = state.alternatives.map((alt, i) => `
    <tr>
      <td><input class="cell-input name-input" value="${esc(alt.name)}"
            onchange="editAlt(${i},'name',this.value)"></td>
      <td>$<input class="cell-input" style="width:82px" type="number" step="0.01" value="${alt.revenue}"
            onchange="editAlt(${i},'revenue',this.value)"></td>
      <td>$<input class="cell-input" style="width:82px" type="number" step="0.01" value="${alt.std}"
            onchange="editAlt(${i},'std',this.value)"></td>
      <td><input class="cell-input" type="number" step="1" value="${alt.orders}"
            onchange="editAlt(${i},'orders',this.value)"></td>
      <td>$<input class="cell-input" style="width:70px" type="number" step="1" value="${alt.unit_cost}"
            onchange="editAlt(${i},'unit_cost',this.value)"></td>
      <td>$<input class="cell-input" style="width:96px" type="number" step="1000" value="${alt.fixed_cost}"
            onchange="editAlt(${i},'fixed_cost',this.value)"></td>
      <td style="text-align:right"><button class="row-del" title="Delete alternative"
            onclick="deleteAlt(${i})" aria-label="Delete alternative">×</button></td>
    </tr>`).join("");
  return `${stepsHTML("empirical")}
  <div class="emp-head"><div>
      <div class="section-title" style="font-size:24px;margin-top:0">Empirical data input</div>
      <div class="section-sub">Edit the financial assumptions used by both decision techniques.</div></div>
    <div class="btn-group">
      <button class="btn-ghost" onclick="resetDefaults()">↺&nbsp; Reset defaults</button>
      <button class="btn-ghost" onclick="addAlt()">+&nbsp; Add alternative</button>
    </div></div>
  <div class="panel data-table"><table>
    <thead><tr><th>Alternative</th><th>Revenue / Order</th><th>Risk / Std Dev</th>
      <th>Baseline Orders</th><th>Unit Cost</th><th>Fixed Cost</th><th></th></tr></thead>
    <tbody>${rows}</tbody></table>
    <div class="table-foot">${state.alternatives.length} alternatives&nbsp;&nbsp;·&nbsp;&nbsp;Currency: USD</div>
  </div>
  <div class="error-text" id="empError"></div>`;
}
async function editAlt(i, key, value) {
  if (key === "name") state.alternatives[i].name = value.trim();
  else state.alternatives[i][key] = parseFloat(value);
  try { await calculate(); const e = $("#empError"); if (e) e.style.display = "none"; }
  catch (err) { const e = $("#empError"); if (e) { e.textContent = err.message; e.style.display = "block"; } }
}
async function addAlt() {
  let n = state.alternatives.length + 1, name = "Alternative " + n;
  while (state.alternatives.some(a => a.name === name)) name = "Alternative " + (++n);
  state.alternatives.push({name, revenue: 0, std: 0, orders: 0, unit_cost: 0, fixed_cost: 0});
  await calculate().catch(() => {});
  render();
}
async function deleteAlt(i) {
  if (state.alternatives.length <= 1) return;
  state.alternatives.splice(i, 1);
  await calculate().catch(() => {});
  render();
}

/* ---------------- Decision Techniques ---------------- */
function sliderFill(el) {
  const pct = (el.value - el.min) / (el.max - el.min) * 100;
  el.style.background = `linear-gradient(to right, var(--accent-btn) ${pct}%, var(--border) ${pct}%)`;
}
function techniquesHTML() {
  const s = state.settings;
  const total = (+s.p_high || 0) + (+s.p_moderate || 0) + (+s.p_low || 0);
  const valid = Math.abs(total - 100) < 1e-9;
  return `${stepsHTML("techniques")}
  <div class="section-title" style="font-size:24px;margin-top:34px">Decision techniques</div>
  <div class="section-sub">Select one or both methods. Inputs update according to your selection.</div>
  <div class="tech-grid">
    <div class="panel tech-card ${state.techniques.mc ? "" : "off"}" id="mcCard">
      <div class="tech-head" onclick="toggleTechnique('mc')" style="cursor:pointer">
        <div class="check">✓</div><h3>Monte Carlo Simulation</h3>
        <span class="badge ${state.techniques.mc ? "badge-green" : "badge-amber"}">${state.techniques.mc ? "SELECTED" : "NOT SELECTED"}</span></div>
      <div class="tech-desc">Model uncertainty across repeated demand and revenue trials.</div>
      <div class="field-grid">
        <div class="field"><label>Simulation iterations</label>
          <input type="number" id="iterations" min="10" step="100" value="${s.iterations}"></div>
        <div class="field"><label>Random seed</label>
          <input type="number" id="seed" step="1" value="${s.seed}"></div>
        <div class="field"><label>Minimum demand</label>
          <div class="slider-val" id="demandMinVal">${s.demand_min}%</div>
          <input type="range" id="demandMin" min="10" max="150" step="1" value="${s.demand_min}"
            oninput="onDemand('min',this)"></div>
        <div class="field"><label>Maximum demand</label>
          <div class="slider-val" id="demandMaxVal">${s.demand_max}%</div>
          <input type="range" id="demandMax" min="50" max="200" step="1" value="${s.demand_max}"
            oninput="onDemand('max',this)"></div>
      </div>
    </div>
    <div class="panel tech-card ${state.techniques.da ? "" : "off"}" id="daCard">
      <div class="tech-head" onclick="toggleTechnique('da')" style="cursor:pointer">
        <div class="check">✓</div><h3>Decision Analysis</h3>
        <span class="badge ${state.techniques.da ? "badge-green" : "badge-amber"}">${state.techniques.da ? "SELECTED" : "NOT SELECTED"}</span></div>
      <div class="tech-desc">Evaluate payoffs under three possible market demand states.</div>
      <div class="prob-row"><label>High demand</label>
        <div class="prob-input"><input type="number" id="pHigh" min="0" max="100" step="1"
          value="${s.p_high}" oninput="onProb()"><span>%</span></div></div>
      <div class="prob-row"><label>Moderate demand</label>
        <div class="prob-input"><input type="number" id="pModerate" min="0" max="100" step="1"
          value="${s.p_moderate}" oninput="onProb()"><span>%</span></div></div>
      <div class="prob-row"><label>Low demand</label>
        <div class="prob-input"><input type="number" id="pLow" min="0" max="100" step="1"
          value="${s.p_low}" oninput="onProb()"><span>%</span></div></div>
      <span class="badge ${valid ? "badge-green" : "badge-red"}" id="probTotal">
        TOTAL ${total}% · ${valid ? "VALID" : "INVALID"}</span>
    </div>
  </div>
  <div class="calc-row">
    <button class="btn" id="calcBtn" onclick="calculateAndGo()">Calculate &amp; Update Decision</button>
    <button class="btn-ghost" onclick="resetDefaults()">↺&nbsp; Reset defaults</button>
    <span class="calc-note">Your existing results will refresh after calculation.</span>
  </div>
  <div class="error-text" id="techError"></div>`;
}
function toggleTechnique(which) {
  state.techniques[which] = !state.techniques[which];
  render();
}
function onDemand(which, el) {
  sliderFill(el);
  if (which === "min") $("#demandMinVal").textContent = el.value + "%";
  else $("#demandMaxVal").textContent = el.value + "%";
}
function onProb() {
  const total = (+$("#pHigh").value || 0) + (+$("#pModerate").value || 0) + (+$("#pLow").value || 0);
  const valid = Math.abs(total - 100) < 1e-9;
  const pill = $("#probTotal");
  pill.textContent = `TOTAL ${total}% · ${valid ? "VALID" : "INVALID"}`;
  pill.className = "badge " + (valid ? "badge-green" : "badge-red");
}
async function calculateAndGo() {
  const err = $("#techError"), btn = $("#calcBtn");
  const show = msg => { err.textContent = msg; err.style.display = "block"; };
  err.style.display = "none";
  if (!state.techniques.mc && !state.techniques.da)
    return show("Select at least one decision technique.");
  state.settings.iterations = parseInt($("#iterations").value, 10);
  state.settings.seed = parseInt($("#seed").value, 10);
  state.settings.demand_min = parseFloat($("#demandMin").value);
  state.settings.demand_max = parseFloat($("#demandMax").value);
  state.settings.p_high = parseFloat($("#pHigh").value);
  state.settings.p_moderate = parseFloat($("#pModerate").value);
  state.settings.p_low = parseFloat($("#pLow").value);
  if (!(state.settings.iterations >= 10)) return show("Simulation iterations must be at least 10.");
  if (state.settings.demand_min >= state.settings.demand_max)
    return show("Minimum demand must be lower than maximum demand.");
  const total = state.settings.p_high + state.settings.p_moderate + state.settings.p_low;
  if (Math.abs(total - 100) > 1e-9)
    return show("State probabilities must total 100% (currently " + total + "%).");
  btn.disabled = true; btn.textContent = "Calculating…";
  try { await calculate(); go("executive"); }
  catch (e) { show(e.message); btn.disabled = false; btn.textContent = "Calculate & Update Decision"; }
}

/* ---------------- Detailed Calculations ---------------- */
function matrixTable(matrix) {
  const rows = state.alternatives.map(alt => `<tr><td>${esc(alt.name)}</td>` +
    matrix[alt.name].map(v => `<td class="${v < 0 ? "neg" : ""}">${money(v)}</td>`).join("") + `</tr>`).join("");
  return `<div class="panel calc-table"><table>
    <thead><tr><th>Alternative</th><th>High</th><th>Moderate</th><th>Low</th></tr></thead>
    <tbody>${rows}</tbody></table></div>`;
}
function calculationsHTML() {
  const r = state.results, s = state.settings;
  const rec = mcOf(r.recommended);
  const tabs = [["monte-carlo","Monte Carlo"],["payoff","Payoff table"],["regret","Regret table"],
                ["criteria","Decision criteria"],["manual","Manual check"]];
  const trials = rec.first_five.map(t => `<tr>
      <td>${String(t.trial).padStart(2, "0")}</td><td>$${t.revenue.toFixed(2)}</td>
      <td>${num(t.orders)}</td><td>$${num(t.unit_cost)}</td><td>${money(t.fixed_cost)}</td>
      <td class="${t.profit < 0 ? "neg" : ""}">${money(t.profit)}</td></tr>`).join("");
  const crit = [
    ["Maximax", r.winners.maximax, r.criteria[r.winners.maximax].maximax, "Highest possible payoff", false],
    ["Maximin", r.winners.maximin, r.criteria[r.winners.maximin].maximin, "Best worst-case payoff", true],
    ["Minimax regret", r.winners.minimax_regret, r.criteria[r.winners.minimax_regret].max_regret, "Lowest maximum regret", true],
    ["EMV", r.winners.emv, r.criteria[r.winners.emv].emv, "Highest weighted expected payoff", true],
  ].map(([label, who, val, note, accent]) => `
    <div class="panel criterion"><div class="label">${label}</div>
      <div class="who ${accent ? "accent" : ""}">${esc(who)}</div>
      <div class="val">${money(val)}</div><div class="note">${note}</div></div>`).join("");
  const emvAlt = r.winners.emv, pay = r.payoff[emvAlt];
  return `${stepsHTML("calculations")}
  <div class="eyebrow section-eyebrow"><span class="accent">05</span>&nbsp;&nbsp;/&nbsp;&nbsp;MODEL TRANSPARENCY</div>
  <div class="section-title">Detailed calculations &amp; verification</div>
  <div class="section-sub">Inspect the formulas, intermediate values, and decision rules behind the recommendation.</div>
  <div class="calc-tabs">${tabs.map(([id, label]) =>
    `<button class="calc-tab ${state.calcTab === id ? "active" : ""}"
       onclick="calcTabGo('${id}')">${label}</button>`).join("")}</div>

  <div class="panel formula-panel" id="sec-monte-carlo">
    <div class="label">Monte Carlo profit model</div>
    <div class="formula">Net Profit = (Simulated Revenue / Order − Unit Cost) × Simulated Orders − Fixed Cost</div>
    <div class="formula-sub">Revenue is sampled from a normal distribution; orders are sampled uniformly between the configured demand bounds (${s.demand_min}%–${s.demand_max}% of baseline, seed ${s.seed}, ${num(s.iterations)} iterations${s.promo_discount ? `, ${s.promo_discount}% promo discount` : ""}).</div>
  </div>
  <div class="calc-section">
    <div class="panel-title" style="font-size:20px">First five simulation trials · ${esc(r.recommended)}</div>
    <div class="panel-sub">Illustrative rows using the configured random seed and model assumptions.</div>
    <div class="panel calc-table"><table>
      <thead><tr><th>Trial</th><th>Sim. Revenue / Order</th><th>Sim. Orders</th>
        <th>Unit Cost</th><th>Fixed Cost</th><th>Net Profit</th></tr></thead>
      <tbody>${trials}</tbody></table></div>
  </div>

  <div class="panel formula-panel" style="margin-top:34px">
    <div class="label">Decision analysis · payoff and regret logic</div>
    <div class="formula" style="font-size:17px">Payoff = (Revenue / Order − Unit Cost) × (Baseline Orders × Demand Multiplier) − Fixed Cost</div>
    <div class="formula-sub">High demand 1.25×&nbsp;&nbsp;&nbsp;·&nbsp;&nbsp;&nbsp;Moderate demand 1.00×&nbsp;&nbsp;&nbsp;·&nbsp;&nbsp;&nbsp;Low demand 0.75×<br>
    Regret = Best payoff in the demand state − Alternative payoff<br>
    <span style="color:var(--accent);font-weight:600">EMV = Σ (State probability × State payoff) · Probabilities must total 100%.</span></div>
  </div>

  <div class="calc-section" id="sec-payoff">
    <div class="panel-title" style="font-size:20px">Payoff matrix · Net profit by demand state</div>
    <div class="panel-sub">USD · Demand multipliers: High 1.25×, Moderate 1.00×, Low 0.75×</div>
    ${matrixTable(r.payoff)}
  </div>
  <div class="calc-section" id="sec-regret">
    <div class="panel-title" style="font-size:20px">Regret matrix · Opportunity loss</div>
    <div class="panel-sub">Each cell = best payoff in that demand state − alternative payoff.</div>
    ${matrixTable(r.regret)}
  </div>
  <div class="calc-section" id="sec-criteria">
    <div class="panel-title" style="font-size:20px">Decision criteria · Best alternative by rule</div>
    <div class="panel-sub">The four rules evaluate different attitudes toward uncertainty.</div>
    <div class="criteria-grid">${crit}</div>
  </div>
  <div class="manual-strip" id="sec-manual">
    <div class="label">Manual EMV check · ${esc(emvAlt)}</div>
    <div class="manual-formula">(${s.p_high}% × ${money(pay[0])}) + (${s.p_moderate}% × ${money(pay[1])}) + (${s.p_low}% × ${money(pay[2])}) = ${money(r.criteria[emvAlt].emv)}</div>
  </div>`;
}
function calcTabGo(id) {
  state.calcTab = id;
  document.querySelectorAll(".calc-tab").forEach(t =>
    t.classList.toggle("active", t.textContent.trim().toLowerCase().startsWith(
      { "monte-carlo": "monte", "payoff": "payoff", "regret": "regret",
        "criteria": "decision", "manual": "manual" }[id])));
  const target = document.getElementById("sec-" + id);
  if (target) target.scrollIntoView({behavior: "smooth", block: "start"});
}

/* ---------------- Shell ---------------- */
function render(animate = true) {
  renderSidebar();
  const pages = {executive: executiveHTML, problem: problemHTML, empirical: empiricalHTML,
                 techniques: techniquesHTML, calculations: calculationsHTML};
  $("#content").innerHTML =
    `<div class="${animate ? "page-anim" : ""}">` + headerHTML() + pages[state.page]() + `</div>`;
  document.querySelectorAll("input[type=range]").forEach(sliderFill);
}
function go(page) {
  state.page = page;
  render();
  $("#content").scrollTo({top: 0, behavior: "smooth"});
}
function toggleTheme() {
  state.theme = state.theme === "light" ? "dark" : "light";
  document.documentElement.dataset.theme = state.theme;
  render(false);
}
(async function init() {
  try { await calculate(); }
  catch (e) { $("#content").innerHTML = `<p style="padding:40px;color:var(--red)">${esc(e.message)}</p>`; return; }
  render();
})();
</script>
</body>
</html>
"""

import math
import statistics
import random

try:
    import numpy as np
except Exception:
    np = None

STATES = [("High", 1.25), ("Moderate", 1.00), ("Low", 0.75)]

def _percentile(sorted_vals, q):
    if not sorted_vals:
        return 0.0
    pos = (len(sorted_vals) - 1) * (q / 100.0)
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return float(sorted_vals[int(pos)])
    return float(sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (pos - lo))

def py_run_monte_carlo(alternatives, iterations, seed, demand_min_pct, demand_max_pct, discount_factor=1.0):
    results = []
    if np is not None:
        np.random.seed(int(seed))
        for alt in alternatives:
            eff_rev = alt["revenue"] * discount_factor
            eff_std = alt["std"] * discount_factor
            sim_rev = np.random.normal(eff_rev, eff_std / np.sqrt(100), iterations)
            sim_ord = np.random.uniform(demand_min_pct * alt["orders"],
                                         demand_max_pct * alt["orders"], iterations)
            profit = (sim_rev - alt["unit_cost"]) * sim_ord - alt["fixed_cost"]
            results.append({
                "name": alt["name"],
                "expected": round(float(np.mean(profit)), 2),
                "volatility": round(float(np.std(profit)), 2),
                "var5": round(float(np.percentile(profit, 5)), 2),
                "loss_probability": round(float(np.mean(profit < 0) * 100), 2),
                "p5": round(float(np.percentile(profit, 5)), 2),
                "p95": round(float(np.percentile(profit, 95)), 2),
                "min": round(float(np.min(profit)), 2),
                "max": round(float(np.max(profit)), 2),
                "first_five": [
                    {"trial": i + 1, "revenue": round(float(sim_rev[i]), 2),
                     "orders": int(round(float(sim_ord[i]))),
                     "unit_cost": alt["unit_cost"], "fixed_cost": alt["fixed_cost"],
                     "profit": round(float(profit[i]), 2)}
                    for i in range(min(5, iterations))
                ],
            })
    return results

def py_run_decision_analysis(alternatives, probabilities, discount_factor=1.0):
    payoff = {}
    for alt in alternatives:
        margin = (alt["revenue"] * discount_factor) - alt["unit_cost"]
        payoff[alt["name"]] = [
            round(margin * (alt["orders"] * mult) - alt["fixed_cost"], 2)
            for _, mult in STATES
        ]
    best_per_state = [max(payoff[name][j] for name in payoff) for j in range(len(STATES))]
    regret = {name: [round(best_per_state[j] - payoff[name][j], 2)
                     for j in range(len(STATES))] for name in payoff}
    criteria = {}
    for name in payoff:
        criteria[name] = {
            "maximax": max(payoff[name]),
            "maximin": min(payoff[name]),
            "max_regret": max(regret[name]),
            "emv": round(sum(payoff[name][j] * probabilities[j]
                             for j in range(len(STATES))), 2),
        }
    winners = {
        "maximax": max(criteria, key=lambda n: criteria[n]["maximax"]),
        "maximin": max(criteria, key=lambda n: criteria[n]["maximin"]),
        "minimax_regret": min(criteria, key=lambda n: criteria[n]["max_regret"]),
        "emv": max(criteria, key=lambda n: criteria[n]["emv"]),
    }
    return payoff, regret, criteria, winners

def compute_python_baseline():
    s = DEFAULT_SETTINGS
    mc = py_run_monte_carlo(
        DEFAULT_ALTERNATIVES, s["iterations"], s["seed"],
        s["demand_min"] / 100.0, s["demand_max"] / 100.0, 1.0
    )
    ranking = sorted(mc, key=lambda r: r["expected"], reverse=True)
    for i, row in enumerate(ranking):
        row["rank"] = i + 1
    probs = [s["p_high"] / 100.0, s["p_moderate"] / 100.0, s["p_low"] / 100.0]
    payoff, regret, criteria, winners = py_run_decision_analysis(DEFAULT_ALTERNATIVES, probs, 1.0)
    return {
        "alternatives": DEFAULT_ALTERNATIVES,
        "settings": s,
        "monte_carlo": mc,
        "ranking": [{"rank": r["rank"], "name": r["name"], "expected": r["expected"]} for r in ranking],
        "recommended": ranking[0]["name"],
        "payoff": payoff,
        "regret": regret,
        "criteria": criteria,
        "winners": winners,
    }

defaults_json = json.dumps({
    "problem": DEFAULT_PROBLEM,
    "alternatives": DEFAULT_ALTERNATIVES,
    "settings": DEFAULT_SETTINGS,
    "initial_results": compute_python_baseline(),
})

HTML_FIXED = HTML.replace(
    "async function calculate() {",
    """let useInitialPython = true;
async function calculate() {
  if (useInitialPython && DEFAULTS.initial_results) {
    useInitialPython = false;
    state.results = JSON.parse(JSON.stringify(DEFAULTS.initial_results));
    if (!state.baselineWinner) state.baselineWinner = state.results.recommended;
    return state.results;
  }"""
).replace(
    "async function resetDefaults() {",
    "async function resetDefaults() {\n  useInitialPython = true;"
)

rendered_html = HTML_FIXED.replace("__DEFAULTS_JSON__", defaults_json)
components.html(rendered_html, height=1050, scrolling=False)
