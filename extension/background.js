/* BAREBONES PROJECTS® | Explicit user-triggered browser capture. */
const HOST = 'com.barebones.omaskills';
chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({id:'skillhub-selection',title:'Send selection to Skill Hub draft',contexts:['selection']});
  chrome.contextMenus.create({id:'skillhub-page',title:'Scan page into Skill Hub draft',contexts:['page']});
});
async function deliver(tab, selection='') {
  if (!tab || !/^https?:\/\//.test(tab.url || '')) return;
  let text=selection;
  if (!text) {
    const out=await chrome.scripting.executeScript({target:{tabId:tab.id},func:()=>document.body?.innerText?.slice(0,50000)||''});
    text=out?.[0]?.result||'';
  }
  if (!text.trim()) return;
  chrome.runtime.sendNativeMessage(HOST,{action:'capture',title:(tab.title||'Captured page').slice(0,200),url:tab.url,text:text.slice(0,50000)},response=>{
    if (chrome.runtime.lastError || !response?.ok) console.warn('Skill Hub capture failed: check native host registration');
  });
}
chrome.contextMenus.onClicked.addListener((info,tab)=>{
  if (info.menuItemId==='skillhub-selection') deliver(tab,info.selectionText||'');
  if (info.menuItemId==='skillhub-page') deliver(tab);
});
chrome.action.onClicked.addListener(tab=>deliver(tab));
