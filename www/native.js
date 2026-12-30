/* دعم التطبيق الأصلي: حفظ ومشاركة الملفات (PDF / Excel / ZIP) بدل التنزيل من المتصفح */
(function(){
  if(!window.Capacitor||!Capacitor.isNativePlatform||!Capacitor.isNativePlatform())return;
  const P=()=>Capacitor.Plugins||{};
  const b64=b=>new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(String(r.result).split(',')[1]);r.onerror=no;r.readAsDataURL(b)});
  async function saveShare(href,name){
    try{
      const blob=await (await fetch(href)).blob(),data=await b64(blob);
      const clean=String(name||'file').replace(/[\\/:*?"<>|]+/g,'_');
      const r=await P().Filesystem.writeFile({path:clean,data,directory:'CACHE'});
      await P().Share.share({title:clean,url:r.uri,dialogTitle:'حفظ أو مشاركة الملف'});
    }catch(e){if(!/cancel/i.test(String(e&&e.message||e)))alert('تعذّر حفظ الملف: '+(e&&e.message||e))}
  }
  const orig=HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click=function(){
    if(this.hasAttribute('download')&&/^(blob:|data:)/.test(this.href)){saveShare(this.href,this.getAttribute('download'));return}
    return orig.apply(this,arguments);
  };
  document.addEventListener('click',e=>{
    const a=e.target.closest&&e.target.closest('a[download]');
    if(a&&/^(blob:|data:)/.test(a.href)){e.preventDefault();saveShare(a.href,a.getAttribute('download'))}
  },true);
})();
