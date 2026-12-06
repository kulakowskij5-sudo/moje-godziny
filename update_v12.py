from pathlib import Path

p = Path("index.html")
s = p.read_text()

replacements = [
(
'footer{text-align:center;color:var(--muted);font-size:12px;padding:10px 0 25px}',
'footer{text-align:center;color:var(--muted);font-size:12px;padding:10px 0 25px}\n.goalbox{margin-top:16px;padding:14px;background:#edf5f0;border-radius:13px}.goalmeta{display:flex;justify-content:space-between;align-items:center;margin:12px 0 8px;gap:8px}.goalmeta strong{font-size:16px}.goalmeta span{font-size:13px;color:var(--muted)}.progress{height:11px;background:#d7e5dc;border-radius:20px;overflow:hidden}.progress>div{height:100%;width:0;background:var(--green);border-radius:20px;transition:width .2s}'
),
(
'<div class="stats">\n<div class="stat"><small id="hoursLabel">Відпрацьовано</small><strong id="totalHours">0 год</strong></div>\n<div class="stat"><small id="moneyLabel">Заробіток</small><strong id="totalMoney">0,00 zł</strong></div>\n</div>',
'<div class="stats">\n<div class="stat"><small id="hoursLabel">Відпрацьовано</small><strong id="totalHours">0 год</strong></div>\n<div class="stat"><small id="moneyLabel">Заробіток</small><strong id="totalMoney">0,00 zł</strong></div>\n</div>\n<div class="goalbox">\n<h2 id="goalTitle">Ціль на місяць</h2>\n<label id="goalLabel" for="monthlyGoal">Місячна ціль (годин)</label>\n<input id="monthlyGoal" type="number" min="0.1" step="0.1" value="160">\n<div class="goalmeta"><strong id="goalWorked">0 / 160 год</strong><span id="goalPercent">0%</span></div>\n<div class="progress"><div id="goalBar"></div></div>\n<div class="sub" id="goalRemaining">Залишилося: 160 год</div>\n</div>'
),
(
"replaceAsk:'Замінити поточні записи даними з резервної копії?'},",
"replaceAsk:'Замінити поточні записи даними з резервної копії?',goalTitle:'Ціль на місяць',goalLabel:'Місячна ціль (годин)',goalLeft:'Залишилося',goalOver:'Понад ціль',goalDone:'Ціль виконано'},"
),
(
"replaceAsk:'Zastąpić obecne wpisy danymi z kopii zapasowej?'}",
"replaceAsk:'Zastąpić obecne wpisy danymi z kopii zapasowej?',goalTitle:'Cel na miesiąc',goalLabel:'Cel miesięczny (godziny)',goalLeft:'Pozostało',goalOver:'Ponad cel',goalDone:'Cel osiągnięty'}"
),
(
"let settings=JSON.parse(localStorage.getItem('mg_settings')||'{\"ui\":\"uk\",\"record\":\"pl\",\"rate\":\"31.40\"}');",
"let settings=JSON.parse(localStorage.getItem('mg_settings')||'{\"ui\":\"uk\",\"record\":\"pl\",\"rate\":\"31.40\"}');\nsettings.monthGoals=settings.monthGoals||{};"
),
(
"const map={subtitle:'subtitle',summary:'summaryTitle',hours:'hoursLabel',money:'moneyLabel',add:'addTitle'",
"const map={subtitle:'subtitle',summary:'summaryTitle',hours:'hoursLabel',money:'moneyLabel',goalTitle:'goalTitle',goalLabel:'goalLabel',add:'addTitle'"
),
(
"$('totalMoney').textContent=fmtMoney(money);",
"""$('totalMoney').textContent=fmtMoney(money);
 const monthKey=today.slice(0,7);
 const monthHours=records.filter(r=>r.date.slice(0,7)===monthKey).reduce((sum,r)=>sum+duration(r),0);
 const goal=Number(settings.monthGoals[monthKey]??160);
 const percent=goal>0?monthHours/goal*100:0;
 $('monthlyGoal').value=goal;
 $('goalWorked').textContent=monthHours.toLocaleString(settings.ui==='pl'?'pl-PL':'uk-UA',{maximumFractionDigits:2})+' / '+goal+' '+d.hoursShort;
 $('goalPercent').textContent=Math.round(percent)+'%';
 $('goalBar').style.width=Math.min(100,percent)+'%';
 if(monthHours<goal){
  $('goalRemaining').textContent=d.goalLeft+': '+(goal-monthHours).toLocaleString(settings.ui==='pl'?'pl-PL':'uk-UA',{maximumFractionDigits:2})+' '+d.hoursShort;
 }else if(monthHours>goal){
  $('goalRemaining').textContent=d.goalOver+': '+(monthHours-goal).toLocaleString(settings.ui==='pl'?'pl-PL':'uk-UA',{maximumFractionDigits:2})+' '+d.hoursShort;
 }else{
  $('goalRemaining').textContent=d.goalDone;
 }"""
),
(
"$('rate').addEventListener('change',e=>{settings.rate=e.target.value;save()});",
"""$('rate').addEventListener('change',e=>{settings.rate=e.target.value;save()});
$('monthlyGoal').addEventListener('change',e=>{
 const value=Number(e.target.value);
 if(!Number.isFinite(value)||value<=0){render();return}
 const monthKey=today.slice(0,7);
 settings.monthGoals=settings.monthGoals||{};
 settings.monthGoals[monthKey]=value;
 save();render();
});"""
)
]

for old, new in replacements:
    count = s.count(old)
    if count != 1:
        raise SystemExit("ПОМИЛКА: не знайдено або неоднозначний фрагмент: " + old[:70])
    s = s.replace(old, new, 1)

p.write_text(s)

sw = Path("sw.js")
w = sw.read_text()
if "moje-godziny-v2" not in w:
    raise SystemExit("ПОМИЛКА: не знайдено кеш v2")
sw.write_text(w.replace("moje-godziny-v2", "moje-godziny-v3", 1))

print("УСПІХ: додано місячну ціль, кеш оновлено до v3.")
