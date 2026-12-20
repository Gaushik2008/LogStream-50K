from playwright.sync_api import sync_playwright
from pathlib import Path
import time, json
import os
base=os.environ.get('BASE_URL','http://127.0.0.1:8000/')
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 for name in ['LogStream-50K']:
  c=b.new_context(viewport={'width':1280,'height':800});page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  page.goto(base);print(name, 'loaded',flush=True)
  if True:
   page.wait_for_timeout(450);assert page.evaluate('document.documentElement.scrollHeight<=innerHeight+1'), 'Desktop console overflows vertically';assert page.locator('.log-row').count()==60;assert '50,' in page.locator('#total').inner_text();page.locator('#pause').click();old=page.locator('#total').inner_text();page.wait_for_timeout(400);assert old==page.locator('#total').inner_text()
   page.locator('#level').select_option('ERROR');page.locator('#search').fill('Database');page.wait_for_timeout(250);page.locator('#next').click();assert 'Match' in page.locator('#status').inner_text();first=page.locator('#status').inner_text();page.locator('#search').press('Enter');assert page.locator('#status').inner_text()!=first;page.locator('#search').press('Shift+Enter');assert page.locator('#status').inner_text()==first;assert page.locator('.log-row').count()==60;page.locator('#previous').click();page.locator('#latest').click();page.locator('#pause').click()
   v=page.locator('#viewport');v.evaluate('(e)=>e.scrollTop=Math.max(0,e.scrollTop-600)');page.wait_for_function("!document.querySelector('#latest').hidden");top=v.evaluate('(e)=>e.scrollTop');page.wait_for_timeout(650);assert abs(v.evaluate('(e)=>e.scrollTop')-top)<=1
   assert page.locator('.log-row').count()==60;page.locator('#latest').click();page.wait_for_function("document.querySelector('#latest').hidden");assert v.evaluate('(e)=>Math.abs(e.scrollHeight-e.clientHeight-e.scrollTop)<3')
   page.locator('#level').select_option('ALL');page.locator('#search').fill('[');page.locator('#search').press('Enter');assert 'No matches' in page.locator('#status').inner_text()
   page.locator('#search').fill('request');page.locator('#search').press('Enter');page.wait_for_function("document.querySelectorAll('.log-row mark').length>0");assert page.locator('.log-row').count()==60
  assert not errors,errors
  page.wait_for_timeout(200);page.screenshot(path='screenshot.jpg',type='jpeg',quality=88,full_page=True)
  page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(200);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),name+' horizontal overflow'
  # Validate rendered controls at the phone breakpoint; intentionally tiny pixel
  # cells and color swatches are excluded from the general target-size contract.
  assert page.evaluate('''() => [...document.querySelectorAll('button:not(#grid button):not(#palette button), select')].filter(e=>e.getClientRects().length && getComputedStyle(e).visibility!=='hidden').every(e=>{const r=e.getBoundingClientRect();return r.width>0 && r.height>=38 && r.left>=-1 && r.right<=innerWidth+1})'''), 'Mobile controls clipped or too small'
  page.screenshot(path='screenshot-mobile.jpg',type='jpeg',quality=88,full_page=True)
  for width,height in [(320,700),(768,1024),(1024,768),(1440,900)]:
   page.set_viewport_size({'width':width,'height':height});page.wait_for_timeout(80);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),name+' overflow at '+str(width)
  page.set_viewport_size({'width':390,'height':844});assert page.locator('#viewport').evaluate('(e)=>e.scrollWidth>e.clientWidth');assert page.locator('.log-row').count()==60
  assert not errors,errors
  print(name,'browser smoke PASS',flush=True);c.close()
 b.close()
