import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
function comparison(k,c,csv,source){
  const lines=csv.trimEnd().split(/\r?\n/);const header=lines.shift();
  if(header!=='panel,x_grid_index,y_grid_index,x_pt,y_pt,total_signal_charge_pC,fast_signal_charge_arb_units,vector_marker_multiplicity')throw Error('CSV header');
  const points=lines.map(l=>l.split(','));
  if(points.length!==c.unique||points.reduce((s,r)=>s+Number(r[7]),0)!==c.paths||new Set(points.map(r=>r[1]+','+r[2])).size!==c.unique||points.some(r=>r[0]!==k||r.length!==8||r.slice(1).some(v=>!Number.isFinite(Number(v)))||!Number.isInteger(+r[7])||+r[7]<1))throw Error('CSV integrity '+k);
  const [cx,cy,rx,ry]=c.crop,W=rx-cx,H=ry-cy;
  const inverse=(v,t)=>{const [p0,v0]=t[0],[p1,v1]=t[t.length-1];return p0+(v-v0)*(p1-p0)/(v1-v0)};
  const X=v=>inverse(v,c.x_ticks)-cx,Y=v=>inverse(v,c.y_ticks)-cy;
  const residual=Math.max(...points.flatMap(r=>[Math.abs(X(+r[5])+cx- +r[3]),Math.abs(Y(+r[6])+cy- +r[4])]));
  const tickResidual=t=>Math.max(...t.map(([p,v])=>Math.abs(p-inverse(v,t))));
  if(residual>1e-5||Math.max(tickResidual(c.x_ticks),tickResidual(c.y_ticks))>c.coordinate_allowance_pt)throw Error('calibration '+k);
  if(points.some(r=>X(+r[5])<0||X(+r[5])>W||Y(+r[6])<0||Y(+r[6])>H))throw Error('outside crop '+k);
  const f=v=>Number(v).toFixed(4),esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
  const text=(x,y,s,size=6,anchor='middle',extra='')=>`<text x="${f(x)}" y="${f(y)}" font-size="${size}" text-anchor="${anchor}" ${extra}>${esc(s)}</text>`;
  const line=(x,y,x2,y2,stroke='#333',width=.35)=>`<line x1="${f(x)}" y1="${f(y)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${stroke}" stroke-width="${width}"/>`;
  const xx=points.map(r=>+r[5]),yy=points.map(r=>+r[6]);
  const xmax=c.x_ticks[c.x_ticks.length-1][1],ymax=c.y_ticks[c.y_ticks.length-1][1];
  const left=X(Math.min(0,...xx)-.04*xmax),right=X(Math.max(xmax,...xx)+.015*xmax),bottom=Y(Math.min(0,...yy)-.04*ymax),top=Y(Math.max(ymax,...yy)+.02*ymax);
  let axes=line(left,top,left,bottom)+line(left,bottom,right,bottom);
  for(const [,v] of c.x_ticks)axes+=line(X(v),bottom,X(v),bottom-2)+text(X(v),bottom+6,v,5);
  for(const [,v] of c.y_ticks)axes+=line(left,Y(v),left+2,Y(v))+text(left-2,Y(v)+1.5,v,5,'end');
  const reconstruction=points.map(r=>`<circle cx="${f(X(+r[5]))}" cy="${f(Y(+r[6]))}" r=".40" fill="#006d9c"/>`).join('');
  const overlay=points.map(r=>`<circle cx="${f(X(+r[5]))}" cy="${f(Y(+r[6]))}" r=".55" fill="none" stroke="#0074b3" stroke-width=".22" opacity=".8"/>`).join('');
  const stride=W+24,w=3*stride+12,h=H+72;
  const image=`<use xlink:href="#source"/>`;
  const panel=(i,title,body)=>`<g transform="translate(${12+i*stride} 32)">${text(W/2,-6,title,7)}${body}</g>`;
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w*3}" height="${h*3}" viewBox="0 0 ${w} ${h}" font-family="Arial,sans-serif" fill="#20272c"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="${W}" height="${H}" xlink:href="data:image/png;base64,${source.replace(/\s/g,'')}"/></defs>${text(w/2,10,`Fonte and Peskov (2002), Figure 6 | ${c.gas}, ${c.gap_mm} mm`,9)}${panel(0,'Original PDF crop',image)}${panel(1,'Reconstructed from final CSV',axes+reconstruction+text(W/2,H+7,'Total signal charge (pC)',5.5)+text(-5,H/2,'Fast signal charge (arb. units)',5.5,'middle',`transform="rotate(-90 -5 ${H/2})"`))}${panel(2,'Final CSV superimposed',image+overlay)}${text(w/2,H+51,`${c.unique} distinct coordinates; ${c.paths} vector marker paths. Coincident multiplicities retained in CSV.`,6)}${text(w/2,H+61,'Unthresholded 72 dpi source crop. Blue points/rings mark CSV coordinates; not event counts or model predictions.',5.5)}${text(w/2,H+69,'Provisional extraction; independent graphical and scientific review pending.',5.5)}</svg>\n`;
  return {svg,checks:{unique_positions:points.length,marker_paths:c.paths,maximum_multiplicity:Math.max(...points.map(r=>+r[7])),roundtrip_pt:residual,x_tick_residual_pt:tickResidual(c.x_ticks),y_tick_residual_pt:tickResidual(c.y_ticks),coordinate_allowance_pt:c.coordinate_allowance_pt,negative_total_coordinates:xx.filter(v=>v<0).length,negative_fast_coordinates:yy.filter(v=>v<0).length,all_points_inside_crop:true,independent_review:false}};
}
const d=process.argv[2]||resolve(dirname(fileURLToPath(import.meta.url)),'../fonte_peskov_2002');
const cfg=JSON.parse(readFileSync(resolve(d,'figure_6_phase45_calibration.json'),'utf8'));
const git=b=>createHash('sha1').update(`blob ${b.length}\0`).update(b).digest('hex');
const raw=JSON.parse(readFileSync(resolve(d,'raw/figure_6_phase45_packed_geometry.json'),'utf8'));
const checks={};
for(const [k,c] of Object.entries(cfg.panels)){
 const src=readFileSync(resolve(d,`figures/figure_6_${k}_source.png`));
 const packed=Buffer.from(raw.packed[k],'base64');
 if(packed.length!==4*c.unique||git(src)!==c.png_git_blob)throw Error('source geometry or image hash '+k);
 const v=(p,t)=>{const [a,b]=t[0],[c,d]=t[t.length-1];return b+(p-a)*(d-b)/(c-a)};
 const rows=[];for(let i=0;i<packed.length;i+=4){const u=packed.readUInt32BE(i),x=c.min_grid[0]+(u>>>20),y=c.min_grid[1]+((u>>>10)&1023),n=u&1023;rows.push([k,x,y,(x*.12).toFixed(2),(y*.12+.08).toFixed(2),v(x*.12,c.x_ticks).toFixed(9),v(y*.12+.08,c.y_ticks).toFixed(9),n]);}
 const reconstructed='panel,x_grid_index,y_grid_index,x_pt,y_pt,total_signal_charge_pC,fast_signal_charge_arb_units,vector_marker_multiplicity\n'+rows.map(r=>r.join(',')).join('\n')+'\n';
 const csv=readFileSync(resolve(d,`digitized/figure_6_${k}.csv`));
 if(git(csv)!==c.csv_git_blob||!csv.equals(Buffer.from(reconstructed)))throw Error('CSV hash or regeneration '+k);
 const result=comparison(k,c,csv.toString('utf8'),src.toString('base64'));
 writeFileSync(resolve(d,`figures/figure_6_${k}_comparison.svg`),result.svg);
 checks[k]=result.checks;
}
console.log(JSON.stringify(checks,null,2));
