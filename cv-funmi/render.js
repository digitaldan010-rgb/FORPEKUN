const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for (const [h,pdf] of [['cv-receptionist.html','Funmilayo_Obebe_CV_Receptionist.pdf'],['cv-hr.html','Funmilayo_Obebe_CV_HR.pdf'],['cv-general.html','Funmilayo_Obebe_CV.pdf'],['cv-sales.html','Funmilayo_Obebe_CV_Sales_Associate.pdf']]){
const p=await b.newPage();await p.goto('file://'+process.cwd()+'/'+h);await p.waitForTimeout(300);
console.log(h,await p.evaluate(()=>{const pg=document.querySelector('.page');return [pg.scrollHeight,pg.clientHeight]}));
await p.pdf({path:pdf,format:'A4',printBackground:true});await p.setViewportSize({width:794,height:1123});await p.screenshot({path:'/tmp/claude-0/s/744696149444/scratchpad/'+h+'.png'});}
await b.close()})()
