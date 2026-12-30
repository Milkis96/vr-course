(function(){
  const esc=s=>String(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
  const RX=/(\/\/[^\n]*)|("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')|(#\w+)|\b(int|float|double|char|void|if|else|for|while|do|return|switch|case|break|continue|default|struct|const|long|unsigned|sizeof|NULL|typedef|new|delete|nullptr)\b|\b(\d+(?:\.\d+)?f?)\b/g;
  const CSK=/^(public|private|protected|class|using|static|string|bool|true|false|foreach|in|var|null|this|override|ref|out|base|namespace)$/;
  const CK=/^(int|float|double|char|void|if|else|for|while|do|return|switch|case|break|continue|default|struct|const|long|unsigned|sizeof|new|delete|typedef)$/;
  const RXC=/(\/\/[^\n]*)|(\$?"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')|(#\w+)|\b([A-Za-z_]\w*)\b|\b(\d+(?:\.\d+)?f?)\b/g;
  function hlCs(src){let out='',last=0;src.replace(RXC,(m,c,s,p,w,n,i)=>{out+=esc(src.slice(last,i));last=i+m.length;const kw=w&&(CSK.test(w)||CK.test(w));out+=(w&&!kw)?esc(m):'<span class="'+(c?'c':s?'s':(p||kw)?'k':'nm')+'">'+esc(m)+'</span>';return m;});return out+esc(src.slice(last));}
  function hl(src,cs){if(cs)return hlCs(src);let out='',last=0;src.replace(RX,(m,c,s,p,k,n,i)=>{out+=esc(src.slice(last,i));last=i+m.length;out+='<span class="'+(c?'c':s?'s':(p||k)?'k':'nm')+'">'+esc(m)+'</span>';return m;});return out+esc(src.slice(last));}
  window.hlC=hl;
  document.querySelectorAll('pre.code').forEach(p=>{p.innerHTML=hl(p.textContent,p.classList.contains('cs'))});
  function build(root,T){
  if(!T||!root) return;
  root.className='tracer';
  root.innerHTML='<div class="tr-body"><div class="tr-code"></div><div class="tr-state"><div><div class="lbl">'+(T.memLabel||'지금 있는 변수')+'</div><div class="tr-mem"></div></div><div><div class="lbl">'+(T.outLabel||'화면에 나온 글자')+'</div><div class="tr-out"></div></div><div class="tr-note" aria-live="polite"></div></div></div><div class="tr-ctrl"><button type="button" data-a="reset">처음으로</button><button type="button" data-a="prev">한 줄 뒤로</button><button type="button" data-a="next" class="primary">다음 줄 실행</button><span class="pos"></span></div>';
  const q=s=>root.querySelector(s);
  q('.tr-code').innerHTML=T.code.map((l,i)=>'<div class="tr-line"><span class="ln">'+(i+1)+'</span><span>'+(hl(l,T.cs)||' ')+'</span></div>').join('');
  const lines=[...root.querySelectorAll('.tr-line')];
  let step=0;
  function stateAt(n){const mem={};let out='';for(let i=0;i<n;i++){const s=T.steps[i];if(s.mem)for(const k in s.mem){if(s.mem[k]===null)delete mem[k];else mem[k]=s.mem[k];}if(s.out)out+=s.out;}return{mem,out};}
  function show(v){
    if(Array.isArray(v))return '<div class="arr">'+v.map((x,i)=>'<div class="ac"><span class="cell">'+esc(x)+'</span><small>['+i+']</small></div>').join('')+'</div>';
    if(v&&typeof v==='object'&&v.f)return '<div class="rec">'+Object.keys(v.f).map(k=>'<span>'+esc(k)+' : <b>'+esc(v.f[k])+'</b></span>').join('')+'</div>'+(v.a?'<small>'+esc(v.a)+'</small>':'');
    if(v&&typeof v==='object')return '<span class="cell">'+esc(v.v)+'</span><small>'+esc(v.a)+'</small>';
    return '<span class="cell">'+esc(v)+'</span>';
  }
  function render(){
    const cur=stateAt(step),prev=stateAt(Math.max(0,step-1));
    lines.forEach((el,i)=>el.classList.toggle('on',step>0&&T.steps[step-1].ln===i));
    const keys=Object.keys(cur.mem);
    q('.tr-mem').innerHTML=keys.length?keys.map(k=>'<div class="named'+(step>0&&JSON.stringify(cur.mem[k])!==JSON.stringify(prev.mem[k])?' changed':'')+'"><span class="nametag">'+esc(k)+'</span>'+show(cur.mem[k])+'</div>').join(''):'<span class="empty">아직 만든 변수가 없어요</span>';
    q('.tr-out').textContent=cur.out;
    q('.tr-note').textContent=step===0?'"다음 줄 실행"을 눌러 시작해요.':T.steps[step-1].note;
    q('.pos').textContent=step+' / '+T.steps.length;
    q('[data-a=prev]').disabled=q('[data-a=reset]').disabled=step===0;
    q('[data-a=next]').disabled=step===T.steps.length;
  }
  root.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const a=b.dataset.a;if(a==='next'&&step<T.steps.length)step++;else if(a==='prev'&&step>0)step--;else if(a==='reset')step=0;else return;render();});
  render();
  }
  build(document.getElementById('tracer'),window.TRACE);
  document.querySelectorAll('[data-trace]').forEach(el=>build(el,(window.TRACES||{})[el.dataset.trace]));
})();
