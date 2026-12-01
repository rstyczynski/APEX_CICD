import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {chromium} from 'playwright';
const out=path.resolve('ui-results');await fs.mkdir(out,{recursive:true});
const browser=await chromium.launch({headless:true}),page=await browser.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:1});
const records=[];
async function shot(name,caption){const file=name+'.png';await page.screenshot({path:path.join(out,file),fullPage:false});records.push({file,caption,url:page.url(),title:await page.title(),timestamp:new Date().toISOString(),viewport:{width:1600,height:1000},visibleText:(await page.locator('body').innerText()).slice(0,20000)});}
try{
 for(const number of [1,2]){
  await page.goto('https://github.com/rstyczynski/APEX_CICD_E.21/pull/'+number,{waitUntil:'networkidle',timeout:60000});
  await shot('public-pr'+number+'-starting','Actual public PR '+number+' starting view');
  const checks=page.getByText(/All checks have failed|Some checks were not successful|All checks have passed|Merging is blocked/).first();
  if(await checks.count()){await checks.scrollIntoViewIfNeeded();await shot('public-pr'+number+'-checks','Actual visible PR '+number+' check summary');}
 }
 if(process.env.E21_RUN_ID){await page.goto('https://github.com/rstyczynski/APEX_CICD_E.21/actions/runs/'+process.env.E21_RUN_ID,{waitUntil:'networkidle',timeout:60000});await shot('public-workflow-status','Actual native workflow status at capture time');}
 // This is the unchanged offline gallery source and its local image assets.
 const file=pathToFileURL(path.resolve('progress/E.21/screenshots/index.html')).href;
 await page.goto(file,{waitUntil:'load'});await page.locator('img').last().waitFor();
 const bad=await page.locator('img').evaluateAll(imgs=>imgs.filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src));if(bad.length)throw Error('Gallery images failed to decode: '+bad.join(','));
 await shot('gallery-overview','Offline gallery thumbnail overview in an actual browser viewport');
 await page.locator('a[href="#capture-0"]').first().click();
 await page.locator('#capture-0').getByRole('link',{name:'Next',exact:true}).click();if(!page.url().endsWith('#capture-1'))throw Error('Next navigation failed');
 await shot('gallery-next','Actual Next navigation to the second interaction');
 await page.locator('#capture-1').getByRole('link',{name:'Previous',exact:true}).click();if(!page.url().endsWith('#capture-0'))throw Error('Previous navigation failed');
 await page.locator('#capture-0').getByRole('link',{name:'Full resolution',exact:true}).click();if(!page.url().endsWith('.png'))throw Error('Full-resolution navigation failed');
 await shot('gallery-full-resolution','Actual opening of the full-resolution image');
 records.push({kind:'gallery-check',imagesDecoded:true,next:true,previous:true,fullResolution:true,offlineFile:true});
}finally{
 await fs.writeFile(path.join(out,'observations.json'),JSON.stringify({run:process.env.GITHUB_RUN_ID,source:process.env.GITHUB_SHA,method:'Isolated GitHub-hosted Playwright browser test; public GitHub pages and unchanged offline local gallery',browser:browser.version(),records},null,2)+'\n');await browser.close();
}
