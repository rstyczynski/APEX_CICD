import {pathToFileURL} from 'node:url';
import path from 'node:path';
const {marked}=await import(pathToFileURL(path.join(process.env.E23_NODE_MODULES,'marked/lib/marked.esm.js')));
let source='';for await(const chunk of process.stdin)source+=chunk;
let result=marked.parse(source);
result=result.replace(/<h([1-6])>(.*?)<\/h\1>/g,(m,l,s)=>`<h${l} id="${s.replace(/<[^>]*>/g,'').toLowerCase().replace(/[^\w\s-]/g,'').trim().replace(/ /g,'-')}">${s}</h${l}>`);
process.stdout.write(result);
