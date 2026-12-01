'use strict';
// Only the trusted publisher job receives APXTEST_SIGNING_KEY; candidate execution never does.
const fs=require('node:fs'),crypto=require('node:crypto'),{hash}=require('../lib/core.cjs');
const file=process.argv[2],origin=JSON.parse(process.env.APXTEST_EXPECTED_ORIGIN);
if(!process.env.APXTEST_SIGNING_KEY)throw Error('Trusted publisher key missing');
fs.writeFileSync(file+'.signature.json',JSON.stringify({origin,signature:crypto.sign(null,Buffer.from(JSON.stringify(origin)+'\n'+hash(fs.readFileSync(file))),process.env.APXTEST_SIGNING_KEY).toString('base64')},null,2)+'\n');
