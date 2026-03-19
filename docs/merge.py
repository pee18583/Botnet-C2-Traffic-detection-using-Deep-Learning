import os

base = r'C:\Users\prana\Downloads\Botnet C2 Traffic\Botnet C2 Traffic'

p1 = open(os.path.join(base, 'docs', 'part1.html'), 'r', encoding='utf-8').read()
p2 = open(os.path.join(base, 'docs', 'part2.html'), 'r', encoding='utf-8').read()
p3 = open(os.path.join(base, 'docs', 'part3.html'), 'r', encoding='utf-8').read()

header = r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>Botnet C2 Traffic - Full Project Documentation</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;900&family=Fira+Code:wght@400;600&display=swap');
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Inter',sans-serif;background:#f0f4f8;color:#1e293b;font-size:14px;}
@media print{body{background:#fff;font-size:11.5px;}.no-print{display:none!important;}.section{page-break-inside:avoid;}.page-break{page-break-before:always;height:0;}.wrapper{max-width:100%;padding:0;}.cover{page-break-after:always;}}
.wrapper{max-width:900px;margin:0 auto;padding:30px 20px;}
.print-bar{background:#2563eb;color:#fff;padding:14px 24px;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:14px;position:sticky;top:0;z-index:999;}
.print-bar button{background:#fff;color:#2563eb;border:none;padding:8px 20px;border-radius:8px;font-weight:700;cursor:pointer;font-size:14px;}
.cover{background:linear-gradient(135deg,#1e3a8a,#3b82f6);color:#fff;padding:80px 60px;border-radius:20px;margin-bottom:40px;min-height:400px;display:flex;flex-direction:column;justify-content:center;}
.cover .badge{background:rgba(255,255,255,0.15);display:inline-block;padding:6px 18px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:1px;margin-bottom:30px;border:1px solid rgba(255,255,255,0.3);}
.cover h1{font-size:48px;font-weight:900;line-height:1.1;margin-bottom:16px;}
.cover p{font-size:18px;color:rgba(255,255,255,0.85);line-height:1.6;max-width:560px;}
.cover .meta{margin-top:40px;font-size:13px;color:rgba(255,255,255,0.6);}
.section{background:#fff;border-radius:16px;padding:36px 40px;margin-bottom:28px;border:1px solid #e2e8f0;}
.section-num{display:inline-block;background:#2563eb;color:#fff;width:34px;height:34px;border-radius:50%;text-align:center;line-height:34px;font-weight:900;font-size:14px;margin-right:12px;}
.section h2{font-size:22px;font-weight:800;color:#0f172a;display:flex;align-items:center;margin-bottom:18px;}
.section h3{margin:20px 0 10px;color:#1e40af;}
.section p,.section li{color:#475569;line-height:1.75;}
.section ul,.section ol{padding-left:22px;margin-top:10px;}
.section li{margin-bottom:8px;}
strong{color:#0f172a;}
.box{border-radius:12px;padding:20px 24px;margin:16px 0;}
.box.blue{background:#eff6ff;border-left:4px solid #3b82f6;}
.box.green{background:#f0fdf4;border-left:4px solid #22c55e;}
.box.red{background:#fef2f2;border-left:4px solid #ef4444;}
.box.purple{background:#faf5ff;border-left:4px solid #a855f7;}
.box.yellow{background:#fefce8;border-left:4px solid #eab308;}
.box-title{font-weight:800;font-size:13px;text-transform:uppercase;letter-spacing:.5px;margin-bottom:8px;}
.box.blue .box-title{color:#1d4ed8;}.box.green .box-title{color:#15803d;}.box.red .box-title{color:#dc2626;}.box.purple .box-title{color:#7e22ce;}.box.yellow .box-title{color:#a16207;}
.code-block{background:#0f172a;color:#e2e8f0;padding:20px 24px;border-radius:12px;margin:16px 0;font-family:'Fira Code',monospace;font-size:12px;line-height:1.7;overflow-x:auto;}
.code-block .comment{color:#64748b;}.code-block .keyword{color:#93c5fd;}.code-block .string{color:#86efac;}.code-block .number{color:#fca5a5;}.code-block .fn{color:#fde68a;}
.file-tree{background:#0f172a;color:#94a3b8;padding:24px;border-radius:12px;font-family:'Fira Code',monospace;font-size:13px;line-height:2;margin:16px 0;}
.file-tree .folder{color:#60a5fa;font-weight:700;}.file-tree .file{color:#e2e8f0;}.file-tree .note{color:#64748b;font-size:11px;}
.diagram-wrap{background:#f8fafc;border:1px solid #e2e8f0;border-radius:14px;padding:30px;margin:20px 0;overflow:auto;}
.diagram-title{text-align:center;font-size:12px;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:.5px;margin-bottom:20px;}
.flow{display:flex;align-items:center;gap:0;flex-wrap:wrap;justify-content:center;}
.flow-box{text-align:center;padding:12px 18px;border-radius:10px;font-size:12px;font-weight:700;min-width:110px;}
.flow-arrow{font-size:16px;color:#94a3b8;padding:0 4px;}
.flow-label{font-size:10px;color:#94a3b8;display:block;font-weight:400;margin-top:4px;}
.bg-blue{background:#dbeafe;color:#1e40af;border:2px solid #93c5fd;}
.bg-green{background:#dcfce7;color:#166534;border:2px solid #86efac;}
.bg-red{background:#fee2e2;color:#991b1b;border:2px solid #fca5a5;}
.bg-yellow{background:#fef9c3;color:#854d0e;border:2px solid #fde047;}
.bg-purple{background:#f3e8ff;color:#581c87;border:2px solid #d8b4fe;}
.bg-gray{background:#f1f5f9;color:#334155;border:2px solid #cbd5e1;}
.risk-meter{display:flex;align-items:center;gap:12px;margin:12px 0;}
.risk-track{flex:1;height:18px;border-radius:999px;background:#f1f5f9;overflow:hidden;border:1px solid #e2e8f0;}
.risk-fill{height:100%;border-radius:999px;font-size:10px;color:#fff;font-weight:700;line-height:18px;padding-left:8px;}
.risk-legend{font-size:12px;font-weight:700;width:80px;}
.doc-table{width:100%;border-collapse:collapse;font-size:12.5px;margin:16px 0;}
.doc-table th{background:#f8fafc;color:#64748b;text-transform:uppercase;letter-spacing:.5px;font-size:11px;padding:10px 14px;text-align:left;border-bottom:2px solid #e2e8f0;}
.doc-table td{padding:10px 14px;border-bottom:1px solid #f1f5f9;color:#334155;}
.doc-table tr:last-child td{border:none;}
.stack{display:flex;flex-direction:column;gap:8px;max-width:520px;margin:0 auto;}
.stack-row{display:flex;align-items:stretch;border-radius:10px;overflow:hidden;}
.stack-label{width:100px;flex-shrink:0;padding:14px 12px;font-weight:800;font-size:11px;color:#fff;display:flex;align-items:center;text-align:center;justify-content:center;}
.stack-content{flex:1;padding:12px 16px;font-size:12px;color:#334155;display:flex;align-items:center;line-height:1.5;}
</style>
</head>
<body>
<div class="print-bar no-print">
<span>Botnet C2 Traffic - Complete Documentation</span>
<button onclick="window.print()">Save as PDF (Ctrl+P)</button>
</div>
<div class="wrapper">
'''

footer = '''
</div>
</body>
</html>
'''

final = header + p1 + p2 + p3 + footer
outpath = os.path.join(base, 'Project_Documentation_Report.html')
with open(outpath, 'w', encoding='utf-8') as f:
    f.write(final)
print(f'SUCCESS: Written {len(final)} bytes ({len(final.splitlines())} lines)')
