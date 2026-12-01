// Real viewport-only captures. Credentials enter only between captures.
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import {createRequire} from 'node:module';
const require=createRequire(path.join(process.env.E20_NODE_ROOT||'/tmp/e20-tools','package.json'));
const {chromium}=require('playwright');
const [author,letter,phase,expected]=process.argv.slice(2);
if(!/^[ABCI]$/.test(author)||!(/^[ABC]$/).test(letter))throw Error('invalid fixture');
const state=JSON.parse(await fs.readFile(path.join(os.tmpdir(),'apex-e20-runtime.json'),'utf8'));
const dest='progress/E.20/screenshots',prefix=`${phase}-${author.toLowerCase()}-${letter.toLowerCase()}`;
const browser=await chromium.launch({headless:true,channel:'chrome',executablePath:process.env.E20_CHROMIUM||undefined});
try{
 const page=await browser.newPage({viewport:{width:1440,height:900}});
 const id=820201+'ABC'.indexOf(letter),url=`http://127.0.0.1:8080/ords/e4${author.toLowerCase()}/f?p=${id}:1`;
 await page.goto(url,{waitUntil:'networkidle'});
 if(await page.locator('#P9999_PASSWORD').count()){
  await page.screenshot({path:`${dest}/${prefix}-login.png`,fullPage:false});
  await page.locator('#P9999_USERNAME').fill('E20_USER');
  await page.locator('#P9999_PASSWORD').fill(state.runtime_password);
  await page.getByRole('button',{name:/sign in|log in/i}).click();
  await page.waitForLoadState('networkidle');
 }
 const target=`Feature ${letter} · row 1: retained ${letter} · ${expected}`;
 try{await page.getByText(target,{exact:true}).waitFor({timeout:15000});}
 catch(e){await page.screenshot({path:`${dest}/${prefix}-error.png`,fullPage:false});throw Error(`Expected ${target}; actual ${await page.locator('body').innerText()}`);}
 await page.screenshot({path:`${dest}/${prefix}-result.png`,fullPage:false});
 const result={author,feature:letter,phase,url,expected:target,observed:await page.getByText(target,{exact:true}).innerText(),viewport:{width:1440,height:900},authenticated:true};
 await fs.writeFile(`progress/E.20/tests/browser-${prefix}.json`,JSON.stringify(result,null,2)+'\n');
 console.log('PASS '+target+' on '+author+' actual APEX viewport');
}finally{await browser.close();}
