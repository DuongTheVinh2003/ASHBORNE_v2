import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.dirname(fileURLToPath(import.meta.url));
const pack=path.resolve(root,'../art/ui-sprites/ashborne-ui-v02-2026-11-29');
const manifest=JSON.parse(fs.readFileSync(path.join(pack,'assets/manifest.json'),'utf8'));
const selected=new Set(['buttons','panels','cards','icons','card-logos','badges','slots','intent','control-parts','decoration']);
const assets={};
for(const a of manifest.assets){if(!selected.has(a.group))continue;if(a.group==='icons'&&a.state!=='normal')continue;if(a.group==='card-logos'&&a.state!=='normal')continue;const file=a.png2x||a.png;assets[a.id]='data:image/png;base64,'+fs.readFileSync(path.join(pack,file)).toString('base64');}
fs.writeFileSync(path.join(root,'ui-assets.mjs'),'export const UI_ASSETS='+JSON.stringify(assets)+';\n');
let css=Object.entries(assets).map(([id,url])=>`--ui-${id}:url("${url}");`).join('');
css=':root{'+css+'}\n';
for(const [face,style,weight] of [['Regular','normal',400],['Medium','normal',500],['Italic','italic',400]]){
 const data=fs.readFileSync(path.join(pack,'fonts',`AshborneVeil-${face}.ttf`)).toString('base64');
 css+=`@font-face{font-family:"Ashborne Veil";src:url(data:font/ttf;base64,${data}) format("truetype");font-style:${style};font-weight:${weight};font-display:swap}\n`;
}
css+=fs.readFileSync(path.join(root,'ui-skin.css'),'utf8');
fs.writeFileSync(path.join(root,'ui-bundled.css'),css);
fs.mkdirSync(path.join(root,'ui-licenses'),{recursive:true});
for(const f of ['OFL.txt','SOURCE.txt'])fs.copyFileSync(path.join(pack,'fonts',f),path.join(root,'ui-licenses',f));
fs.writeFileSync(path.join(root,'ui-integration.json'),JSON.stringify({pack:'Ashborne UI Sprites v02',embeddedSprites:Object.keys(assets).length,fonts:['Regular','Medium','Italic'],cardIllustrations:false,source:'art/ui-sprites/ashborne-ui-v02-2026-11-29',scope:'Canonical prototype UI and 2.5D sprite scene'},null,2));
console.log(`Embedded ${Object.keys(assets).length} UI sprites and three Veil font faces.`);
