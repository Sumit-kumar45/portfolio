(() => {
  const $ = (id) => document.getElementById(id);
  const xSelect = $('x-column');
  const ySelect = $('y-column');
  if (!xSelect || !ySelect) return;

  const sampleRows = [
    [1.0, 72, 58], [1.5, 75, 61], [2.0, 78, 64], [2.5, 81, 67],
    [3.0, 79, 69], [3.5, 84, 72], [4.0, 86, 74], [4.5, 82, 73],
    [5.0, 88, 78], [5.5, 90, 81], [6.0, 87, 80], [6.5, 92, 84],
    [7.0, 94, 87], [7.5, 89, 85], [8.0, 96, 91], [8.5, 93, 89],
    [9.0, 97, 94], [9.5, 95, 92], [10.0, 98, 96], [10.5, 91, 90]
  ];
  const sample = {
    headers: ['StudyHours', 'Attendance', 'AssessmentScore'],
    rows: sampleRows,
    label: 'Synthetic learning dataset'
  };
  let dataset = sample;

  function fmt(value) {
    return Number.isFinite(value) ? (Math.round(value * 100) / 100).toString() : '—';
  }
  function escapeText(value) {
    return String(value).replace(/[&<>"']/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
  }
  function numericColumns(data) {
    return data.headers.map((header, index) => ({header, index})).filter(col => data.rows.some(row => Number.isFinite(Number(row[col.index])) && row[col.index] !== '' && row[col.index] !== null));
  }
  function selectedValues() {
    const x = Number(xSelect.value), y = Number(ySelect.value);
    return dataset.rows.map(row => [Number(row[x]), Number(row[y])]).filter(pair => Number.isFinite(pair[0]) && Number.isFinite(pair[1]));
  }
  function mean(values) { return values.reduce((a,b)=>a+b,0) / values.length; }
  function median(values) {
    const sorted = [...values].sort((a,b)=>a-b), mid = Math.floor(sorted.length/2);
    return sorted.length % 2 ? sorted[mid] : (sorted[mid-1] + sorted[mid]) / 2;
  }
  function correlation(xs, ys) {
    if (xs.length < 2) return NaN;
    const mx=mean(xs), my=mean(ys);
    const numerator=xs.reduce((sum,x,i)=>sum+(x-mx)*(ys[i]-my),0);
    const dx=Math.sqrt(xs.reduce((sum,x)=>sum+(x-mx)**2,0));
    const dy=Math.sqrt(ys.reduce((sum,y)=>sum+(y-my)**2,0));
    return dx && dy ? numerator/(dx*dy) : NaN;
  }
  function populateSelectors() {
    const cols = numericColumns(dataset);
    const options = cols.map(c => `<option value="${c.index}">${escapeText(c.header)}</option>`).join('');
    xSelect.innerHTML = options;
    ySelect.innerHTML = options;
    if (cols.length > 1) ySelect.value = String(cols[cols.length - 1].index);
    if (cols.length > 1) xSelect.value = String(cols[0].index);
    if (!cols.length) showError('This CSV does not contain any numeric columns to plot.');
  }
  function updateMetrics(pairs) {
    const xs=pairs.map(p=>p[0]), ys=pairs.map(p=>p[1]);
    $('metric-rows').textContent = dataset.rows.length;
    $('metric-mean').textContent = ys.length ? fmt(mean(ys)) : '—';
    $('metric-median').textContent = ys.length ? fmt(median(ys)) : '—';
    $('metric-correlation').textContent = ys.length ? fmt(correlation(xs,ys)) : '—';
    $('dataset-label').textContent = dataset.label;
  }
  function svgLine(x1,y1,x2,y2,cls='chart-gridline') { return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" class="${cls}"/>`; }
  function renderScatter(pairs) {
    const svg=$('scatter-chart'), W=640,H=300,L=54,R=18,T=18,B=42;
    if (!pairs.length) { svg.innerHTML='<text x="320" y="150" text-anchor="middle" class="chart-label">No numeric rows to plot</text>'; return; }
    const xs=pairs.map(p=>p[0]),ys=pairs.map(p=>p[1]);
    let xmin=Math.min(...xs),xmax=Math.max(...xs),ymin=Math.min(...ys),ymax=Math.max(...ys);
    if(xmin===xmax){xmin-=1;xmax+=1;} if(ymin===ymax){ymin-=1;ymax+=1;}
    const px=x=>L+(x-xmin)/(xmax-xmin)*(W-L-R), py=y=>H-B-(y-ymin)/(ymax-ymin)*(H-T-B);
    let out='';
    for(let i=0;i<5;i++){const y=T+i*(H-T-B)/4;out+=svgLine(L,y,W-R,y);out+=`<text x="${L-10}" y="${y+3}" text-anchor="end" class="chart-label">${fmt(ymax-i*(ymax-ymin)/4)}</text>`;}
    out+=svgLine(L,H-B,W-R,H-B,'chart-axis')+svgLine(L,T,L,H-B,'chart-axis');
    out+=`<text x="${(L+W-R)/2}" y="${H-8}" text-anchor="middle" class="chart-label">${escapeText(dataset.headers[Number(xSelect.value)])}</text>`;
    out+=pairs.map(([x,y])=>`<circle cx="${px(x)}" cy="${py(y)}" r="5" class="chart-point"><title>${escapeText(dataset.headers[Number(xSelect.value)])}: ${fmt(x)}, ${escapeText(dataset.headers[Number(ySelect.value)])}: ${fmt(y)}</title></circle>`).join('');
    svg.innerHTML=out;
  }
  function renderHistogram(pairs) {
    const svg=$('histogram-chart'),W=480,H=300,L=42,R=15,T=18,B=42,vals=pairs.map(p=>p[1]);
    if(!vals.length){svg.innerHTML='<text x="240" y="150" text-anchor="middle" class="chart-label">No values to display</text>';return;}
    let min=Math.min(...vals),max=Math.max(...vals);if(min===max){min-=1;max+=1;}
    const bins=Math.min(8,Math.max(4,Math.ceil(Math.sqrt(vals.length)))),counts=Array(bins).fill(0);
    vals.forEach(v=>{const idx=Math.min(bins-1,Math.floor((v-min)/(max-min)*bins));counts[idx]++;});
    const maxCount=Math.max(...counts,1),plotW=W-L-R,plotH=H-T-B,slot=plotW/bins;
    let out='';
    for(let i=0;i<4;i++){const y=T+i*plotH/3;out+=svgLine(L,y,W-R,y);out+=`<text x="${L-9}" y="${y+3}" text-anchor="end" class="chart-label">${Math.round(maxCount-i*maxCount/3)}</text>`;}
    out+=svgLine(L,H-B,W-R,H-B,'chart-axis');
    counts.forEach((count,i)=>{const h=count/maxCount*(plotH-4),x=L+i*slot+4,y=H-B-h;out+=`<rect x="${x}" y="${y}" width="${Math.max(3,slot-8)}" height="${h}" rx="2" class="hist-bar"><title>${count} rows</title></rect>`;out+=`<text x="${x+(slot-8)/2+4}" y="${H-19}" text-anchor="middle" class="chart-label">${fmt(min+i*(max-min)/bins)}</text>`;});
    svg.innerHTML=out;
  }
  function renderTable() {
    $('data-head').innerHTML='<tr>'+dataset.headers.map(h=>`<th>${escapeText(h)}</th>`).join('')+'</tr>';
    $('data-body').innerHTML=dataset.rows.slice(0,8).map(row=>'<tr>'+dataset.headers.map((_,i)=>`<td>${escapeText(row[i] ?? '')}</td>`).join('')+'</tr>').join('');
    $('preview-count').textContent=`Showing ${Math.min(8,dataset.rows.length)} of ${dataset.rows.length}`;
  }
  function render() {
    hideError();
    const pairs=selectedValues();
    updateMetrics(pairs);renderScatter(pairs);renderHistogram(pairs);renderTable();
    $('scatter-note').textContent=`${pairs.length} numeric row pairs · ${dataset.headers[Number(xSelect.value)]} vs ${dataset.headers[Number(ySelect.value)]}`;
  }
  function showError(message){const el=$('explorer-error');el.textContent=message;el.hidden=false;}
  function hideError(){const el=$('explorer-error');el.hidden=true;el.textContent='';}
  function parseCSV(text) {
    const rows=[];let row=[],field='',quoted=false;
    for(let i=0;i<text.length;i++){
      const ch=text[i],next=text[i+1];
      if(quoted){if(ch==='"'&&next==='"'){field+='"';i++;}else if(ch==='"'){quoted=false;}else{field+=ch;}}
      else if(ch==='"'){quoted=true;}else if(ch===','){row.push(field.trim());field='';}else if(ch==='\n'){row.push(field.trim());if(row.some(v=>v!==''))rows.push(row);row=[];field='';}else if(ch!=='\r'){field+=ch;}
    }
    row.push(field.trim());if(row.some(v=>v!==''))rows.push(row);
    if(rows.length<2)throw new Error('The CSV needs a header row and at least one data row.');
    const headers=rows.shift().map((h,i)=>h||`Column ${i+1}`);
    const normalized=rows.filter(r=>r.some(v=>v!=='')).map(r=>headers.map((_,i)=>r[i]??''));
    if(!normalized.length)throw new Error('No data rows were found in this CSV.');
    return {headers,rows:normalized,label:'Local CSV · '+headers.length+' columns'};
  }
  xSelect.addEventListener('change',render);ySelect.addEventListener('change',render);
  $('reset-data').addEventListener('click',()=>{dataset=sample;populateSelectors();render();});
  $('csv-upload').addEventListener('change',async event=>{
    const file=event.target.files && event.target.files[0];if(!file)return;
    if(file.size>2*1024*1024){showError('Please choose a CSV smaller than 2 MB.');event.target.value='';return;}
    try{dataset=parseCSV(await file.text());populateSelectors();render();}
    catch(error){showError(error.message||'Could not read this CSV.');}
    event.target.value='';
  });
  populateSelectors();render();
})();
