import { lineages } from './data.js';

const NS='http://www.w3.org/2000/svg', W=2600, H=3500;
const byName=new Map(lineages.map(r=>[r.line,r]));
const groups2=[{name:'Huyền Thai',lines:['Sơ Phôi','Trường Tức']},{name:'Giao Nguyên',lines:['Ngự Liên','Phân Giới']}];
const groups3=[{name:'Tố Thể',lines:['Chân Khuôn','Dịch Thai']},{name:'Luân Tức',lines:['Trì Tức','Hoán Kỳ']},{name:'Liên Mệnh',lines:['Cộng Chủ','Chấp Khế']},{name:'Ứng Nguyên',lines:['Chiết Mạch','Hoán Hưởng']}];
const groups4=[{name:'Vọng Thanh',lines:['Tàng Âm','Dụ Ca','Trầm Hống']},{name:'Khuyết Thể',lines:['Phệ Thiết','Tàn Tức','Hư Hài','Vô Lệnh']},{name:'Quy Sinh',lines:['Tịch Tủy','Hoàn Hài']},{name:'Thiên Diện',lines:['Bách Tướng','Vạn Bì','Nghịch Cốt','Hợp Tướng']},{name:'Cộng Mạch',lines:['Cổ Căn','Sơn Cốt','Uyên Mẫu','Lôi Thai']},{name:'Khế Chủ',lines:['Độ Uyên','Thế Ách','Hàm Tàng']},{name:'Thiên Kỳ',lines:['Lưỡng Quang','Nguyệt Hành','Trấn Triều']},{name:'Tá Mệnh',lines:['Song Mạch','Xích Tủy','Dị Tâm','Ly Thai','Túc Linh']}];
const $=id=>document.getElementById(id);
const viewport=$('viewport'),svg=$('tree'),scene=$('scene');
const positions=new Map(),modernPositions=new Map(),groupBounds=new Map();
const connections=make('g',{id:'connections'},scene),drawing=make('g',{id:'nodes'},scene),selectedRoute=make('g',{id:'selected-route'},scene);
let selected=null,selectedSpecies=null,scale=1,tx=0,ty=0,drag=null,suppressClick=false;
function make(tag,attrs={},parent){const n=document.createElementNS(NS,tag);for(const [k,v]of Object.entries(attrs))n.setAttribute(k,String(v));if(parent)parent.append(n);return n;}
function text(parent,x,y,value,cls,attrs={}){const n=make('text',{x,y,class:cls,...attrs},parent);n.textContent=value;return n;}
function line(parent,x1,y1,x2,y2,attrs={}){return make('path',{d:'M '+x1+' '+y1+' C '+x1+' '+((y1+y2)/2)+' '+x2+' '+((y1+y2)/2)+' '+x2+' '+y2,class:'connection',...attrs},parent);}
function interactive(n,action,label){n.setAttribute('role','button');n.setAttribute('tabindex','0');n.setAttribute('aria-label',label);n.addEventListener('click',e=>{if(suppressClick)return;e.stopPropagation();action();});n.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.stopPropagation();action();}});}
function originGroup(group,cx,y,width,tier){
 const left=cx-width/2,h=94+group.lines.reduce((n,name)=>n+55+byName.get(name).species.length*29,0);
 const g=make('g',{'data-group':group.name,class:'cluster-hit'},drawing);
 make('rect',{x:left,y,width,height:h,rx:30,class:'cluster','data-cluster':group.name},g);
 text(g,cx,y+42,group.name,'cluster-title',{'text-anchor':'middle'});
 text(g,cx,y+73,group.lines.length+' dòng · '+group.lines.reduce((n,name)=>n+byName.get(name).species.length,0)+' loài đề xuất','cluster-meta',{'text-anchor':'middle'});
 let yy=y+92;
 for(const name of group.lines){
  const r=byName.get(name),rh=55+r.species.length*29,row=make('g',{'data-line':name,class:'lineage-hit'},g);
  make('rect',{x:left+9,y:yy,width:width-18,height:rh-5,rx:10,class:'row-bg'},row);
  text(row,left+21,yy+29,name+' · '+r.species.length,'lineage-name');
  r.species.forEach((s,i)=>{const n=text(row,left+24,yy+60+i*29,s+(name==='Tàng Âm'&&i===0?' ✓':''),'species-name');n.setAttribute('data-species',s);interactive(n,()=>select(name,s,false,true),s+'; tên loài đề xuất');});
  interactive(row,()=>select(name,null,false,true),name+', tầng '+tier+', '+r.species.length+' loài đề xuất');
  positions.set(name,{x:cx,y:yy+rh/2,left,right:left+width,top:y,bottom:y+h,group:group.name});yy+=rh;
 }
 const bounds={cx,y,bottom:y+h,width,height:h,tier};groupBounds.set(group.name,bounds);return bounds;
}
function modernGroup(group,cx,y,width,extra=false){
 const left=cx-width/2,h=90+group.lines.reduce((n,name)=>{const r=byName.get(name);return n+50+(r.existing.length+r.added.length)*30;},0),g=make('g',{'data-modern-group':group.name},drawing);
 make('rect',{x:left,y,width,height:h,rx:25,class:'cluster'},g);
 text(g,cx,y+40,extra?group.name+' · đường riêng':'Hậu duệ '+group.name,'cluster-title',{'text-anchor':'middle',style:'font-size:27px'});
 const total=group.lines.reduce((n,name)=>{const r=byName.get(name);return n+r.existing.length+r.added.length;},0);
 text(g,cx,y+72,total+' loài ở tầng 5','cluster-meta',{'text-anchor':'middle'});
 let yy=y+94;
 for(const name of group.lines){
  const r=byName.get(name),modern=[...r.existing.map(n=>({name:n,approved:true})),...r.added.map(n=>({name:n,approved:false}))],row=make('g',{'data-line':name,class:'lineage-hit'},g),rh=50+modern.length*30;
  make('rect',{x:left+9,y:yy-10,width:width-18,height:rh-4,rx:9,class:'row-bg'},row);text(row,left+20,yy+15,name,'lineage-name',{style:'font-size:23px'});
  modern.forEach((s,i)=>{const n=text(row,left+24,yy+49+i*30,s.name+(s.approved?'':' ⁺'),'modern-species '+(s.approved?'modern-confirmed':'modern-proposed'));n.setAttribute('data-species',s.name);interactive(n,()=>select(name,s.name,true,true),s.name+(s.approved?', loài đã chốt':', loài đề xuất'));});
  interactive(row,()=>select(name,null,true,true),'Hậu duệ tầng 5 của '+name);modernPositions.set(name,{x:cx,y:yy+rh/2,left,right:left+width,top:y,bottom:y+h,group:group.name,extra});yy+=rh;
 }
 return {cx,y,bottom:y+h,width,height:h};
}
function tierLabel(y,label,description){text(drawing,55,y,label,'tier-label');if(description)text(drawing,55,y+36,description,'cluster-meta');}
function draw(){
 tierLabel(45,'TẦNG 1','Một cụm gốc · năm nguồn có hình thái hiện thân');
 const root=make('g',{class:'cluster-hit'},drawing);make('rect',{x:870,y:90,width:860,height:165,rx:82,class:'cluster'},root);
 text(root,1300,142,'QUÁI CỔ · ELDRIMOR','cluster-title',{'text-anchor':'middle',style:'font-size:43px'});text(root,1300,185,'Thế giới · Linh giới · Âm giới','cluster-meta',{'text-anchor':'middle',style:'font-size:29px'});text(root,1300,223,'Nối Thế–Linh · Nối Thế–Âm','cluster-meta',{'text-anchor':'middle',style:'font-size:29px'});interactive(root,()=>{clearSelection();fitAll();},'Cụm gốc năm nguồn quyền năng; xem toàn cây');
 tierLabel(310,'TẦNG 2','Hai cụm · bốn dòng đã chốt · phương án 6 loài');
 const t2=groups2.map((g,i)=>originGroup(g,690+i*1220,360,1060,2));t2.forEach(n=>line(connections,1300,255,n.cx,n.y));
 tierLabel(755,'TẦNG 3','Bốn cụm · tám dòng đã chốt · phương án 14 loài');
 const t3=groups3.map((g,i)=>originGroup(g,385+i*610,805,550,3));t3.forEach((n,i)=>line(connections,t2[Math.floor(i/2)].cx,t2[Math.floor(i/2)].bottom,n.cx,n.y));
 make('rect',{x:115,y:1185,width:2350,height:65,rx:18,class:'pending-band'},drawing);text(drawing,1290,1227,'TẦNG 3 → TẦNG 4 · Đường nối từng nhánh chưa chốt','pending-label',{'text-anchor':'middle'});
 tierLabel(1310,'TẦNG 4','Tám nhánh · 28 dòng đã chốt · phương án 61 loài');const t4=groups4.map((g,i)=>originGroup(g,225+i*305,1360,278,4));
 tierLabel(2080,'TẦNG 5','Hậu duệ hiện đại · 71 loài trong phương án · dấu ⁺ là loài mới đề xuất');groups4.forEach((g,i)=>{const n=modernGroup(g,225+i*305,2140,278);line(connections,t4[i].cx,t4[i].bottom,n.cx,n.y,{'data-link-group':g.name});});
 tierLabel(2795,'TẦNG 5 · CÁC ĐƯỜNG RIÊNG TỪ TẦNG 2–3','Các tuyến này rút gọn thế hệ trung gian; chọn một dòng phía trên để hiện đường nối.');[...groups2,...groups3].forEach((g,i)=>modernGroup(g,465+(i%3)*825,2860+Math.floor(i/3)*340,755,true));
}

function applyTransform(){scene.setAttribute('transform','translate('+tx+' '+ty+') scale('+scale+')');$('zoom-value').textContent=Math.round(scale*100)+'%';$('zoom-out').disabled=scale<=.099;$('zoom-in').disabled=scale>=1.8;}
function setScale(next,x=viewport.clientWidth/2,y=viewport.clientHeight/2){const n=Math.max(.1,Math.min(1.8,next));tx=x-(x-tx)*n/scale;ty=y-(y-ty)*n/scale;scale=n;applyTransform();}
function fitAll(){const pad=24;scale=Math.max(.1,Math.min(1,(viewport.clientWidth-pad*2)/W,(viewport.clientHeight-pad*2)/H));tx=(viewport.clientWidth-W*scale)/2;ty=(viewport.clientHeight-H*scale)/2;applyTransform();}
function readable(){scale=Math.min(1,Math.max(.5,(viewport.clientWidth-40)/1400));tx=viewport.clientWidth/2-W*scale/2;ty=35;if(selected)focusLine(selected,false);else applyTransform();}
function focusLine(name,modern=false){const p=(modern?modernPositions:positions).get(name);if(!p)return;scale=Math.max(.55,Math.min(.95,viewport.clientWidth/760));tx=viewport.clientWidth/2-p.x*scale;ty=viewport.clientHeight*.38-p.y*scale;applyTransform();}
function html(tag,cls,value){const n=document.createElement(tag);if(cls)n.className=cls;if(value!==undefined)n.textContent=value;return n;}
function speciesList(parent,title,names,approved=false){const block=html('section','detail-section');block.append(html('h3','',title));const list=html('ul','species-list');names.forEach(name=>{const li=html('li');li.append(html('strong','',name));li.append(html('span','status '+(approved?'confirmed':'proposed'),name==='Tàng Thanh Điểu'?'Tạo hình đã duyệt · tên đang đề xuất':approved?'Loài đã chốt':'Loài đề xuất'));if(name===selectedSpecies)li.style.background='#fff6e7';list.append(li);});block.append(list);parent.append(block);}
function showDetail(name){
 const r=byName.get(name),out=$('detail');out.replaceChildren();
 if(!r){
  out.append(html('h2','detail-title','Một hệ, năm tầng'),html('p','detail-subtitle','40 dòng đã chốt · phương án 152 loài'),html('p','detail-copy','Tầng 1 là năm nguồn quyền năng. Từ tầng 2 có sinh vật thực sự; các tầng sau phát triển thành dòng và loài hậu duệ.'),html('p','detail-copy','Đường nối từng nhánh giữa tầng 3 và tầng 4 còn mở. Các cụm thể hiện quan hệ ở cấp quyền năng, chưa xác định mọi quan hệ cha–con cá thể.'));
  const stats=html('section','detail-section');stats.append(html('h3','','Số loài trong phương án'));const ul=html('ul','species-list');[['Tầng 2','6 loài'],['Tầng 3','14 loài'],['Tầng 4','61 loài'],['Tầng 5','71 loài: 37 đã chốt, 34 bổ sung']].forEach(([a,b])=>{const li=html('li');li.textContent=a+' · '+b;ul.append(li);});stats.append(ul);out.append(stats);return;
 }
 out.append(html('h2','detail-title',r.line),html('p','detail-subtitle','Dòng tầng '+r.tier+' · '+r.species.length+' loài tại tầng gốc · '+(r.existing.length+r.added.length)+' hậu duệ tầng 5'),html('p','detail-copy',r.reason));
 const nav=html('div','detail-actions'),ob=html('button','','Xem tầng gốc'),mb=html('button','','Xem hậu duệ');ob.type=mb.type='button';ob.addEventListener('click',()=>focusLine(name,false));mb.addEventListener('click',()=>focusLine(name,true));nav.append(ob,document.createTextNode(' '),mb);out.append(nav);
 speciesList(out,'Loài ở tầng '+r.tier+' · '+r.species.length,r.species);
 if(name==='Tàng Âm'){const img=html('img','approved-art');img.src='./assets/tang-am-loai-01.png';img.alt='Tạo hình loài 1 Tàng Âm đã duyệt: chim cổ lông xanh than, phiến ngà ở cổ–ngực và mô đỏ trầm.';img.loading='lazy';out.append(img,html('p','status','Tàng Thanh Điểu là tên đề xuất cho loài 1. Ảnh phác đã được duyệt; quyền năng và giới hạn của dòng giữ nguyên.'));}
 if(r.existing.length)speciesList(out,'Tầng 5 · loài đã chốt',r.existing,true);if(r.added.length)speciesList(out,'Tầng 5 · loài bổ sung đề xuất',r.added,false);
 out.append(html('p','status','Thủy Tổ là cá thể đầu nguồn của dòng. Các loài được tính độc lập; tên loài mới và số lượng trong phương án đang chờ duyệt.'));
}
function highlight(){
 drawing.querySelectorAll('[data-line]').forEach(n=>{const bg=n.querySelector('.row-bg');if(bg)bg.classList.toggle('highlight-row',n.getAttribute('data-line')===selected);});
 $('directory').querySelectorAll('[data-line]').forEach(n=>n.setAttribute('aria-current',String(n.dataset.line===selected)));selectedRoute.replaceChildren();
 if(selected){const s=positions.get(selected),t=modernPositions.get(selected);if(s&&t&&t.extra){const side=s.x<W/2?35:W-35,routeY=t.top-32,path=make('path',{d:'M '+(side<W/2?s.left:s.right)+' '+s.y+' L '+side+' '+s.y+' L '+side+' '+routeY+' L '+t.x+' '+routeY+' L '+t.x+' '+t.top,class:'direct-connection'},selectedRoute);const title=make('title',{},path);title.textContent=selected+' → hậu duệ tầng 5, rút gọn thế hệ trung gian';}}
}
function select(name,species=null,modern=false,focus=false){if(!byName.has(name))return;selected=name;selectedSpecies=species;showDetail(name);highlight();$('selection-label').textContent=species?name+' · '+species:name+' · tầng gốc '+byName.get(name).tier+' / hậu duệ tầng 5';if(focus)focusLine(name,modern);}
function clearSelection(){selected=null;selectedSpecies=null;showDetail(null);highlight();$('selection-label').textContent='Đang xem toàn bộ phả hệ';}
function directory(){const nav=$('directory');[2,3,4].forEach(t=>{const group=html('div');group.append(html('h3','','Tầng '+t));lineages.filter(r=>r.tier===t).forEach(r=>{const b=html('button');b.type='button';b.dataset.line=r.line;b.setAttribute('aria-current','false');b.append(html('span','',r.line),html('span','',r.species.length+' / '+(r.existing.length+r.added.length)+' loài'));b.addEventListener('click',()=>select(r.line,null,false,true));group.append(b);});nav.append(group);});}
const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
const searchItems=lineages.flatMap(r=>[{label:r.line,line:r.line,tier:r.tier,type:'Dòng đã chốt'},...r.species.map(s=>({label:s,line:r.line,tier:r.tier,type:'Loài đề xuất'})),...r.existing.map(s=>({label:s,line:r.line,tier:5,type:'Loài đã chốt'})),...r.added.map(s=>({label:s,line:r.line,tier:5,type:'Loài đề xuất'}))]);
$('search').addEventListener('input',()=>{const q=normalize($('search').value.trim()),out=$('search-results');out.replaceChildren();if(!q){out.hidden=true;return;}const matches=searchItems.filter(n=>normalize(n.label).includes(q)).slice(0,12);if(!matches.length)out.append(html('p','','Chưa có dòng hoặc loài phù hợp.'));matches.forEach(n=>{const b=html('button');b.type='button';b.append(html('span','',n.label),html('small','',n.type+' · tầng '+n.tier+' · '+n.line));b.addEventListener('click',()=>{select(n.line,n.label===n.line?null:n.label,n.tier===5,true);out.hidden=true;$('search').value=n.label;});out.append(b);});out.hidden=false;});
document.addEventListener('click',e=>{if(!e.target.closest('.search-wrap'))$('search-results').hidden=true;});
$('search').addEventListener('keydown',e=>{if(e.key==='Escape')$('search-results').hidden=true;if(e.key==='ArrowDown'){const b=$('search-results').querySelector('button');if(b){e.preventDefault();b.focus();}}});
viewport.addEventListener('wheel',e=>{e.preventDefault();const b=viewport.getBoundingClientRect();setScale(scale*Math.exp(-e.deltaY*.0011),e.clientX-b.left,e.clientY-b.top);},{passive:false});
viewport.addEventListener('pointerdown',e=>{if(e.button!==0)return;drag={id:e.pointerId,startX:e.clientX,startY:e.clientY,tx,ty,moved:false};viewport.classList.add('dragging');});
viewport.addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const dx=e.clientX-drag.startX,dy=e.clientY-drag.startY;if(Math.abs(dx)+Math.abs(dy)>5){drag.moved=true;if(!viewport.hasPointerCapture(e.pointerId))viewport.setPointerCapture(e.pointerId);}if(drag.moved){tx=drag.tx+dx;ty=drag.ty+dy;applyTransform();}});
function stopDrag(e){if(!drag||drag.id!==e.pointerId)return;const moved=drag.moved;drag=null;viewport.classList.remove('dragging');if(viewport.hasPointerCapture(e.pointerId))viewport.releasePointerCapture(e.pointerId);if(moved){suppressClick=true;setTimeout(()=>suppressClick=false,0);}}
viewport.addEventListener('pointerup',stopDrag);viewport.addEventListener('pointercancel',stopDrag);
viewport.addEventListener('keydown',e=>{if(e.target!==viewport)return;const ds={ArrowLeft:[70,0],ArrowRight:[-70,0],ArrowUp:[0,70],ArrowDown:[0,-70]};if(ds[e.key]){e.preventDefault();tx+=ds[e.key][0];ty+=ds[e.key][1];applyTransform();}else if(e.key==='+'||e.key==='='){e.preventDefault();setScale(scale*1.2);}else if(e.key==='-'){e.preventDefault();setScale(scale/1.2);}else if(e.key==='Home'){e.preventDefault();fitAll();}});
$('zoom-in').addEventListener('click',()=>setScale(scale*1.25));$('zoom-out').addEventListener('click',()=>setScale(scale/1.25));$('fit').addEventListener('click',fitAll);$('readable').addEventListener('click',readable);$('clear-selection').addEventListener('click',clearSelection);
document.querySelectorAll('[data-tier]').forEach(b=>b.addEventListener('click',()=>{const tier=Number(b.dataset.tier),ys={1:170,2:520,3:970,4:1690,5:2460};scale=Math.max(.26,Math.min(.65,(viewport.clientWidth-30)/W));tx=viewport.clientWidth/2-W*scale/2;ty=viewport.clientHeight/2-ys[tier]*scale;document.querySelectorAll('[data-tier]').forEach(n=>n.setAttribute('aria-current',String(n===b)));$('selection-label').textContent='Đang xem tầng '+tier;applyTransform();}));
$('download').addEventListener('click',()=>{
 const copy=svg.cloneNode(true);copy.setAttribute('viewBox','0 0 '+W+' '+H);copy.setAttribute('width',W);copy.setAttribute('height',H);copy.querySelector('#scene').removeAttribute('transform');copy.querySelector('#selected-route').replaceChildren();
 const style=make('style',{},copy);style.textContent='text{font-family:Georgia,serif;fill:#152b3a}.cluster{fill:#fff;stroke:#b7c9d6;stroke-width:2}.cluster-title{font-size:31px;font-weight:bold}.cluster-meta{font-size:23px;fill:#5f7380}.lineage-name{font-size:26px;font-weight:bold}.species-name{font-size:24px;fill:#536b7a}.modern-species{font-size:25px}.modern-proposed{fill:#93652c}.modern-confirmed{fill:#356d5b}.tier-label{font:bold 23px Arial;fill:#728592}.connection{fill:none;stroke:#9ab1c2;stroke-width:2.5}.row-bg{fill:transparent}.highlight-row{fill:transparent}.pending-band{fill:#f3ece1}.pending-label{font-size:25px;fill:#846b4a}';
 const bg=make('rect',{width:W,height:H,fill:'#f7f9fb'});copy.insertBefore(bg,copy.firstChild);const blob=new Blob([new XMLSerializer().serializeToString(copy)],{type:'image/svg+xml;charset=utf-8'}),url=URL.createObjectURL(blob),a=html('a');a.href=url;a.download='ashborne-pha-he-quai-co.svg';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),3000);
});
draw();directory();showDetail(null);new ResizeObserver(()=>{if(!selected)fitAll();else applyTransform();}).observe(viewport);requestAnimationFrame(fitAll);
window.eldrimorDebug={get counts(){return {lineages:lineages.length,rootSpecies:lineages.reduce((n,r)=>n+r.species.length,0),modernSpecies:lineages.reduce((n,r)=>n+r.existing.length+r.added.length,0),confirmedModern:lineages.reduce((n,r)=>n+r.existing.length,0)};},get selection(){return selected;},get scale(){return scale;},focusLine,fitAll};
