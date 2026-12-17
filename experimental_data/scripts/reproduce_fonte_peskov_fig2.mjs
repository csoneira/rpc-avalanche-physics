import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
function decode(s){const alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";let bits=0,v=0,out=[];for(const c of s){if(c==="=")break;const n=alphabet.indexOf(c);if(n<0)continue;v=(v<<6)|n;bits+=6;if(bits>=8){bits-=8;out.push((v>>>bits)&255)}}return out}
function gen(k,r,cal){
 const b=decode(r.vertices_base64),pts=[];if(b.length!==r.vertices*4)throw Error("packed length");for(let i=0;i<b.length;i+=4)pts.push([b[i]*256+b[i+1],b[i+2]*256+b[i+3]]);
 const rows=[];for(let j=0;j<pts.length-1;j++){const [x,y]=pts[j],[xx,yy]=pts[j+1];if(x===xx){if(y===yy)throw Error("zero segment");continue}if(xx<x||yy!==y)throw Error("invalid step geometry");const l=x*.24,R=xx*.24,h=y*.24+.08;rows.push([k,r.path_index,j,l.toFixed(2),R.toFixed(2),h.toFixed(2),((l-159.12)*4/324.72).toFixed(9),((R-159.12)*4/324.72).toFixed(9),((295.04-h)*700/192.48).toFixed(9)]);}
 if(rows.length!==(k==="observed"?68:236))throw Error("count");
 return "series,path_index,segment_index,x_left_pt,x_right_pt,y_pt,charge_left_pC,charge_right_pC,displayed_events_per_20fC\n"+rows.map(r=>r.join(",")).join("\n")+"\n";
}
function comparison(tables,cal,source){
 const [cx,cy,rx,ry]=cal.crop_pt,W=rx-cx,H=ry-cy,X=v=>159.12+v*324.72/4-cx,Y=v=>295.04-v*192.48/700-cy;
 const f=v=>v.toFixed(5),line=(x,y,x2,y2,c="#333",sw=.7)=>`<line x1="${f(x)}" y1="${f(y)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${c}" stroke-width="${sw}"/>`,txt=(x,y,s,size=12,anchor="middle",extra="")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" ${extra}>${s}</text>`;
 let axes=`<rect x="${f(X(0))}" y="${f(Y(700))}" width="${f(X(4)-X(0))}" height="${f(Y(0)-Y(700))}" fill="none" stroke="#333" stroke-width=".7"/>`;
 for(let i=0;i<=8;i++){let v=i*.5;axes+=line(X(v),Y(0),X(v),Y(0)-3)+txt(X(v),Y(0)+13,v,10)}
 for(let i=0;i<=7;i++){let v=i*100;axes+=line(X(0),Y(v),X(0)+3,Y(v))+txt(X(0)-5,Y(v)+3,v,10,"end")}
 axes+=txt((X(0)+X(4))/2,H-2,"Total signal charge (pC)",13)+txt(12,110,"Events/20 fC (as printed)",12,"middle",'transform="rotate(-90 12 110)"');
 let paths="",res=0,checks={};
 for(const [k,csv] of Object.entries(tables)){let rows=csv.trim().split("\n").slice(1).map(l=>l.split(",")),p="",prev=null;
 for(const r of rows){let l=X(+r[6]),R=X(+r[7]),y=Y(+r[8]);res=Math.max(res,Math.abs(l+cx- +r[3]),Math.abs(R+cx- +r[4]),Math.abs(y+cy- +r[5]));if(prev===null)p+=`M${f(l)} ${f(y)}`;else{if(Math.abs(prev-l)>1e-5)throw Error("gap");p+=`L${f(l)} ${f(y)}`}p+=`L${f(R)} ${f(y)}`;prev=R;}
 paths+=`<path d="${p}" fill="none" stroke="${k==="observed"?"#0076ab":"#b44b20"}" stroke-width="1.0" opacity=".85"/>`;
 checks[k]={intervals:rows.length,ordinate_min:Math.min(...rows.map(r=>+r[8])),ordinate_max:Math.max(...rows.map(r=>+r[8])),negative_ordinate_intervals:rows.filter(r=>+r[8]<0).length};
 }
 const xtick=Math.max(...cal.x_ticks_pt.map((p,i)=>Math.abs(p-(159.12+i*324.72/8)))),ytick=Math.max(...cal.y_ticks_pt.map((p,i)=>Math.abs(p-(295.04-i*192.48/7))));
 if(res>1e-5||Math.max(xtick,ytick)>cal.coordinate_allowance_pt)throw Error("calibration");
 const w=3*W+64,h=H+120,panel=(i,title,body)=>`<g transform="translate(${16+i*(W+16)} 64)">${txt(W/2,-13,title,17)}${body}</g>`,im='<use xlink:href="#src"/>';
 return {svg:`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="Arial,sans-serif" fill="#222"><rect width="100%" height="100%" fill="white"/><defs><image id="src" width="${W}" height="${H}" xlink:href="data:image/png;base64,${source.replace(/\s/g,"")}"/></defs>${txt(w/2,24,"Fonte and Peskov (2002), Figure 2: four-gap charge spectrum and self-convolution",20)}${panel(0,"Original PDF crop",im)}${panel(1,"Reconstruction from committed CSVs",axes+paths)}${panel(2,"CSV reconstruction superimposed",im+paths)}${txt(16,H+82,"Blue: observed four-gap spectrum (68 intervals). Orange: published fourfold convolution (236 intervals).",14,"start")}${txt(16,H+101,"Displayed step intervals are not verified original histogram bins. Preserve the printed ordinate; no inferred event counts.",13,"start")}${txt(16,H+116,"Unthresholded 72 dpi grayscale source; independent graphical and scientific review pending.",13,"start")}</svg>\n`,checks:{series:checks,roundtrip_pt:res,x_tick_residual_pt:xtick,y_tick_residual_pt:ytick,coordinate_allowance_pt:cal.coordinate_allowance_pt,independent_review:false}};
}
const d=process.argv[2]||resolve(dirname(fileURLToPath(import.meta.url)),'../fonte_peskov_2002');
const read=p=>readFileSync(resolve(d,p),'utf8');const cal=JSON.parse(read('figure_2_calibration.json')),raw=JSON.parse(read('raw/figure_2_vector_paths.json')).paths,tables={};const git=b=>createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');const expected={"observed":"9b6d710691ef292f804bc55ff4a0f2975da6507d","convolution":"6f05f05cc0d2f44d6310fa462a7b33aec0ccc797"};for(const [k,r] of Object.entries(raw)){const csv=gen(k,r,cal);if(git(Buffer.from(csv))!==expected[k]||csv!==read('digitized/figure_2_'+k+'.csv'))throw Error('CSV mismatch');tables[k]=csv;}
const source=readFileSync(resolve(d,'figures/figure_2_source.png'));if(git(source)!==cal.source_render.git_blob)throw Error('source mismatch');const out=comparison(tables,cal,source.toString('base64'));writeFileSync(resolve(d,'figures/figure_2_comparison.svg'),out.svg);console.log(JSON.stringify(out.checks,null,2));
