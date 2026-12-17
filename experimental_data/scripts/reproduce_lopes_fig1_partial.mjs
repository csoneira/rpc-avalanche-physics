import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
function generate(raw,cal,source){
 const rows=raw.trim().split(/\r?\n/).slice(1).map(l=>l.split(",").map(Number));
 const [[x0,q0],[x1,q1]]=cal.x_axis.anchors,[[y0,n0],[y1,n1]]=cal.y_axis.anchors,[cx,cy,rx,ry]=cal.crop_px,W=rx-cx,H=ry-cy;
 const q=x=>q0+(x-x0)*(q1-q0)/(x1-x0),n=y=>10**(Math.log10(n0)+(y-y0)*(Math.log10(n1)-Math.log10(n0))/(y1-y0));
 const X=v=>x0+(v-q0)*(x1-x0)/(q1-q0)-cx,Y=v=>y0+(Math.log10(v)-Math.log10(n0))*(y1-y0)/(Math.log10(n1)-Math.log10(n0))-cy;
 if(rows.length!==20||rows.some((r,i)=>r[0]!==i||r[1]>=r[2]||r[1]<cx||r[2]>rx||r[3]<cy||r[3]>ry||(i&&r[1]!==rows[i-1][2])))throw Error("raw interval integrity");
 const csv="interval,x_left_px,x_right_px,y_px,charge_left_pC,charge_right_pC,displayed_events\n"+rows.map(([i,l,r,y])=>[i,l,r,y,q(l).toFixed(9),q(r).toFixed(9),n(y).toFixed(9)].join(",")).join("\n")+"\n";
 const points=csv.trim().split("\n").slice(1).map(l=>l.split(",").map(Number));
 const residual=Math.max(...points.flatMap(r=>[Math.abs(X(r[4])+cx-r[1]),Math.abs(X(r[5])+cx-r[2]),Math.abs(Y(r[6])+cy-r[3])]));
 const tickResidual=Math.max(...cal.y_axis.intermediate_tick_reading_px.map(([p,v])=>Math.abs(p-(Y(v)+cy))));
 if(residual>1e-5||tickResidual>cal.coordinate_allowance_px)throw Error("calibration");
 const f=v=>v.toFixed(5),line=(x,y,x2,y2,c="#333",w=.35)=>`<line x1="${f(x)}" y1="${f(y)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${c}" stroke-width="${w}"/>`,txt=(x,y,s,size=6,anchor="middle",extra="")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" ${extra}>${s}</text>`;
 let path=points.map((r,i)=>`${i?"L":"M"}${f(X(r[4]))} ${f(Y(r[6]))}L${f(X(r[5]))} ${f(Y(r[6]))}`).join("");
 const trace=`<path d="${path}" fill="none" stroke="#0079be" stroke-width=".7" stroke-linejoin="round"/>`;
 let axes=line(0,0,0,H)+line(0,H,W,H);
 for(let v=24;v<=34;v+=2)axes+=line(X(v),H,X(v),H+2)+txt(X(v),H+8,v,5);
 for(const v of [15,20,30,40])axes+=line(-2,Y(v),0,Y(v))+txt(-3,Y(v)+1.5,v,5,"end");
 axes+=txt(W/2,H+17,"Total charge (pC)",6)+txt(-14,H/2,"Events (log scale)",5.5,"middle",`transform="rotate(-90 -14 ${H/2})"`);
 const stride=W+25,w=3*stride+15,h=H+88,panel=(i,title,body)=>`<g transform="translate(${19+i*stride} 30)">${txt(W/2,-7,title,7)}${body}</g>`,im='<use xlink:href="#src"/>';
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w*3}" height="${h*3}" viewBox="0 0 ${w} ${h}" font-family="Arial,sans-serif" fill="#222"><rect width="100%" height="100%" fill="white"/><defs><image id="src" width="${W}" height="${H}" xlink:href="data:image/png;base64,${source.replace(/\s/g,"")}"/></defs>${txt(w/2,10,"Lopes, Fonte and Mangiarotti (2012), Fig. 1 | pure isobutane, partial total-charge spectrum",8)}${panel(0,"Original native-pixel crop",im)}${panel(1,"Reconstruction from final CSV",axes+trace)}${panel(2,"Final CSV superimposed",im+trace)}${txt(w/2,H+57,"20 displayed intervals; 24.28–34.85 pC; selected thin black trace only.",6)}${txt(w/2,H+67,"All selected charges exceed the authors' 10 pC streamer boundary. No inferred original counts or binning.",6)}${txt(w/2,H+77,"Crop excludes printed axes and legend; exact PDF and native JPEG hashes, crop and calibration in JSON.",5.5)}${txt(w/2,H+85,"Provisional partial extraction; all other overlapping traces remain unresolved.",5.5)}</svg>\n`;
 return {csv,svg,checks:{intervals:points.length,charge_range_pC:[points[0][4],points.at(-1)[5]],displayed_ordinate_range:[Math.min(...points.map(r=>r[6])),Math.max(...points.map(r=>r[6]))],max_roundtrip_residual_px:residual,intermediate_y_tick_residual_px:tickResidual,coordinate_allowance_px:cal.coordinate_allowance_px,all_intervals_above_streamer_cut:points.every(r=>r[4]>10),independent_review:false}};
}
const d=process.argv[2]||resolve(dirname(fileURLToPath(import.meta.url)),'../lopes_fonte_mangiarotti_2012');const read=p=>readFileSync(resolve(d,p),'utf8');const cal=JSON.parse(read('figure_1_partial_calibration.json'));const source=readFileSync(resolve(d,'figures/figure_1_total_isobutane_source_crop.png'));if(createHash('sha256').update(source).digest('hex')!==cal.crop_sha256)throw Error('source hash');const r=generate(read('raw/figure_1_total_isobutane_partial_pixels.csv'),cal,source.toString('base64'));if(r.csv!==read('digitized/figure_1_total_isobutane_partial.csv'))throw Error('CSV mismatch');writeFileSync(resolve(d,'figures/figure_1_total_isobutane_partial_comparison.svg'),r.svg);console.log(JSON.stringify(r.checks,null,2));
