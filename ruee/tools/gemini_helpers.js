// 뤼에 제미나이 자동 생성 도우미 (2026-12-06). 제미나이 탭(gemini.google.com)에서 javascript_exec로 한 번 실행해 등록한다. 페이지를 새로고침하면 사라지므로 다시 실행.
// (주의: 아래 훅은 재구성본이다. 세션에서 쓰던 원본은 fetch/XHR 훅이었다. 동작이 안 되면 "원본 크기 이미지 다운로드" 클릭 시 생기는 blob을 잡는 방식으로 다시 만든다.)
// 사용: window.__res={}; window.__log=[]; BATCH([{name:'S039_04', prompt:WOMAN(옷, 장소, 포즈)}, {name:'S039_02', prompt:FLAY(아이템, 바닥)}]);
//       끝나면 window.__log 마지막이 'BATCH END'. window.__res[이름] = 960x1200 JPEG data URL (결과가 너무 길어 도구 오류로 파일 저장되면 save.sh로 디코드·1080x1350 확장).
// 원본 큰 이미지 가로채기 훅(원본 크기 다운로드가 만드는 3MB 넘는 blob을 window.__blob에 보관):
if(!window.__hooked){window.__hooked=true;
 const _f=window.fetch; window.fetch=async function(...a){const r=await _f.apply(this,a);try{const c=r.clone();c.blob().then(b=>{if(b.size>3e6&&/image/.test(b.type))window.__blob=b;});}catch(e){}return r;};
 const _c=URL.createObjectURL; URL.createObjectURL=function(o){try{if(o&&o.size>3e6&&/image/.test(o.type))window.__blob=o;}catch(e){}return _c.call(URL,o);};
}
window.PROMPT_SUFFIX = " Realistic fabric textures, natural hands with five fingers. No logos, no brand names, no text, no letters. Vertical portrait 4:5 ratio, high-end editorial lookbook photograph, clean bright colors, subtle film grain.";
window.FLAY = (items,floor)=>"Top-down flat lay photograph, camera directly above, on "+floor+". ONLY these items, nothing else, neatly arranged with natural spacing and no person: "+items+". Keep all items within the central 80% of the width and the upper 85% of the height, leave the bottom 12% empty."+PROMPT_SUFFIX;
window.MAN = (outfit,scene)=>"Editorial fashion photograph of a very slim, tall young Korean man in his early 20s with a K-pop idol physique: narrow shoulders, slim waist, long slender legs, clean and youthful. The framing starts just below the chin so no face and no head is visible at all, and goes down to the shoes. Wearing "+outfit+". "+scene+" Effortless relaxed pose, trendy hip magazine styling."+PROMPT_SUFFIX;
window.WOMAN = (outfit,scene,pose)=>"Candid Instagram street-style snapshot, shot on 35mm film, natural mid-motion moment, shallow depth of field. A very slim young Korean woman in her early 20s with a K-pop idol figure: tiny waist, long slender legs. NO face visible: "+pose+". Wearing "+outfit+". "+scene+" Trendy, cool, effortless Seoul fashion-editorial styling with attitude, not a catalog pose."+PROMPT_SUFFIX;
// 포즈 예(뒷모습, 상하체 방향 일치): "FULL BACK VIEW: her whole body, head, shoulders, torso, hips and feet, all face directly away from the camera, we see only her back, both heels visible, walking straight away from the camera, no twisting, torso and legs perfectly aligned in the same direction, head tilted down under the cap"
window.NEWGEN = async function(prompt){
 const nb=[...document.querySelectorAll('a,button')].find(e=>(e.getAttribute('aria-label')||e.innerText||'').trim()==='새 채팅'); if(nb) nb.click();
 await new Promise(r=>setTimeout(r,1500));
 const ed=document.querySelector('div[contenteditable="true"]'); if(!ed) return 'noeditor';
 ed.focus(); document.execCommand('insertText',false,prompt);
 await new Promise(r=>setTimeout(r,800));
 const sb=[...document.querySelectorAll('button')].find(b=>/메시지 보내기|보내기|Send/i.test(b.getAttribute('aria-label')||''));
 if(!sb) return 'nosend'; sb.click();
 for(let i=0;i<120;i++){ await new Promise(r=>setTimeout(r,1000));
  if([...document.querySelectorAll('button')].some(b=>(b.getAttribute('aria-label')||'')==='원본 크기 이미지 다운로드')) {await new Promise(r=>setTimeout(r,2500));return 'ready '+i;} }
 return 'timeout';
};
window.GRAB = async function(){
 window.__blob=null;
 const btn=[...document.querySelectorAll('button')].filter(b=>(b.getAttribute('aria-label')||'')==='원본 크기 이미지 다운로드').pop();
 if(!btn) return 'nobtn';
 btn.click();
 for(let i=0;i<80&&!window.__blob;i++) await new Promise(r=>setTimeout(r,500));
 if(!window.__blob) return 'noblob';
 const bm=await createImageBitmap(window.__blob);
 const H=Math.round(bm.height*0.91), W=Math.round(H*0.8), x=Math.round((bm.width-W)/2);
 const cv=document.createElement('canvas');cv.width=1080;cv.height=1350;
 cv.getContext('2d').drawImage(bm,x,0,W,H,0,0,1080,1350);
 let q=0.9,u;do{u=cv.toDataURL('image/jpeg',q);q-=0.05;}while(u.length>250000&&q>0.4);
 window.__out=u; return bm.width+'x'+bm.height+' len '+u.length;
};
window.REENC = async(w0)=>{const bm=await createImageBitmap(window.__blob);const H=Math.round(bm.height*0.91),W=Math.round(H*0.8),x=Math.round((bm.width-W)/2);const cv=document.createElement('canvas');cv.width=w0;cv.height=Math.round(w0*1.25);cv.getContext('2d').drawImage(bm,x,0,W,H,0,0,cv.width,cv.height);let q=0.85,u;do{u=cv.toDataURL('image/jpeg',q);q-=0.05;}while(u.length>245000&&q>0.3);window.__out=u;return u.length;};
window.BATCH = async(list)=>{for(const it of list){window.__log.push('start '+it.name);let r=await NEWGEN(it.prompt);if(!/^ready/.test(r)){window.__log.push('fail '+it.name+' '+r);continue;}
await GRAB(); await REENC(960); window.__res[it.name]=window.__out; window.__log.push('done '+it.name);}
window.__log.push('BATCH END');};
