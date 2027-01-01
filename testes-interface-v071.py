from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent; errors=[]; total=0
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 page=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1,service_workers='block')
 page.on('pageerror',lambda e: errors.append(str(e)))
 def route(r):
  from urllib.parse import urlparse
  url=urlparse(r.request.url)
  if url.hostname=='garden.test':
   p=root/(url.path.lstrip('/') or 'index.html')
   if p.is_file():r.fulfill(path=str(p));return
  r.abort()
 page.route('**/*',lambda r:r.abort());page.goto('about:blank');page.evaluate("""()=>{let m={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>m[k]||null,setItem:(k,v)=>m[k]=v}});window.fetch=async()=>{throw Error('offline test')}}""");import re
 html=(root/'index.html').read_text();html=re.sub(r'<script[^>]*>.*?</script>','',html);html=re.sub(r'<link[^>]*>','',html);page.set_content(html);page.add_style_tag(content=(root/'style.css').read_text());page.add_script_tag(content=(root/'botanical.js').read_text());page.add_script_tag(content=(root/'app.js').read_text());page.wait_for_function("typeof plantDetail==='function' && typeof db!=='undefined'")
 page.evaluate("""()=>{db.zones=[{id:'room',name:'Sala',env:'interior',az:180,windows:[{az:180,minAlt:0,maxAlt:90,leftBlock:0,rightBlock:0}],hours:0,diffuse:'bright',temp:20,rh:50,notes:''},{id:'balcony',name:'Varanda',env:'exterior',az:0,obstacles:[],hours:2,diffuse:'bright',rain:true,notes:''}];db.weather={time:Date.now(),daily:{time:[today(),add(today(),1),add(today(),2)],temperature_2m_max:[12,11,10],temperature_2m_min:[6,5,4],precipitation_sum:[4,0,3],et0_fao_evapotranspiration:[1,1,1],sunshine_duration:[3600,3600,3600]}};db.plants=[{id:'p1',name:'Corações-emaranhados — nome longo sem espaços ABCDEFGHIJKLMNOPQRSTUVWXYZ',customName:'Corações-emaranhados — nome longo sem espaços ABCDEFGHIJKLMNOPQRSTUVWXYZ',species:'Ceropegia woodii',type:'softSucculent',zone:'room',photo:'',notes:'Original',sensor:{id:'s1',name:'Flower care',label:'FC-01',mac:'AA:BB:CC:DD:EE:FF',dry:12,wet:40,reading:{at:new Date().toISOString(),zoneId:'room',moisture:15,temp:20,lux:3000,ec:400}},sensorHistory:[{at:'2026-12-30T12:00:00Z',sensorId:'s1',moisture:12,temp:20,lux:300,ec:400}]}];save();go('Plantas');plantDetail('p1')}""")
 def test(name, fn):
  global total
  assert fn(),name
  print('PASS',name);total+=1
 for width in [320,360,390,430]:
  page.set_viewport_size({'width':width,'height':844})
  def bounds():
   return page.evaluate("""()=>{let h=document.querySelector('.modal-title').getBoundingClientRect(),t=document.querySelector('.modal-title h2').getBoundingClientRect(),b=document.querySelector('.modal-close').getBoundingClientRect(),m=document.querySelector('#modal');return b.left>=t.right-1&&Math.abs(b.right-h.right)<2&&Math.abs(b.top-h.top)<2&&b.width>=44&&m.scrollWidth<=m.clientWidth+1}""")
  test(f'X no topo direito e sem scroll horizontal a {width}px',bounds)
 page.add_style_tag(content='h2{font-size:37.5px!important}')
 test('Texto aumentado, botão mantém alinhamento',bounds)
 page.evaluate("closeModal();go('Biblioteca')")
 # navigation may use 'Biblioteca' or existing internal name, inspect
 test('Biblioteca disponibiliza registo manual',lambda:page.get_by_role('button',name='Registar espécie manualmente').count()==1)
 page.locator('#libraryQuery').fill('Espécie exemplo XYZ')
 page.get_by_role('button',name='Registar espécie manualmente').click()
 test('Nome livre pré-preenchido',lambda:page.locator('#ps').input_value()=='Espécie exemplo XYZ')
 page.locator('#plantSave').click();page.wait_for_timeout(100)
 test('Espécie livre guardada no inventário',lambda:page.evaluate("db.plants.some(p=>p.species==='Espécie exemplo XYZ')"))
 page.evaluate("go('Biblioteca');openBotanical(catalog.findIndex(c=>c[1]==='Dracaena reflexa var. angustifolia'))")
 page.get_by_role('button',name='Associar a planta existente').click();page.locator('#assocPlant').select_option('p1');page.get_by_role('button',name='Rever e guardar').click()
 test('Associação abre ficha existente com espécie pré-selecionada',lambda:page.locator('#ps').input_value()=='Dracaena reflexa var. angustifolia')
 page.locator('#plantSave').click();page.wait_for_timeout(100)
 test('Associação preserva ID, nome, sensor e histórico',lambda:page.evaluate("(()=>{let p=db.plants.find(x=>x.id==='p1');return p.species==='Dracaena reflexa var. angustifolia'&&p.notes==='Original'&&p.sensor.id==='s1'&&p.sensor.dry===12&&readingHistory(p).length===2&&db.plants.length===2})()"))
 page.evaluate("editPlant('p1')");page.locator('#pz').select_option('balcony')
 test('Localização exterior diferencia risco térmico',lambda:'Desaconselhada' in page.locator('#locationAdvice').inner_text() and '4 °C' in page.locator('#locationAdvice').inner_text())
 test('Comparar zonas mostra Sala e vantagem',lambda:'Alternativas com vantagem demonstrada' in page.locator('#locationAdvice').inner_text())
 page.locator('#plantSave').click();page.wait_for_timeout(100)
 test('Mudança de zona conserva arquivo e retira leitura antiga de localização',lambda:page.evaluate("(()=>{let p=db.plants.find(x=>x.id==='p1');return p.zone==='balcony'&&!p.sensor.reading&&readingHistory(p).length===2})()"))
 page.evaluate("editZone('room')");page.get_by_text('Obstáculos e palas',exact=True).click();page.locator('#angleA0').fill('40');page.locator('#angleB0').fill('100');page.get_by_role('button',name='Calcular e aplicar').click()
 test('Pala por dimensões aplica ângulo decimal',lambda:page.evaluate("zoneDraft.windows[0].maxAlt===21.8") and '21.8' in page.locator('#angleStatus0').inner_text())
 page.get_by_role('button',name='Guardar zona').click();page.wait_for_timeout(100)
 test('Ângulo decimal persistido',lambda:page.evaluate("db.zones.find(z=>z.id==='room').windows[0].maxAlt===21.8"))
 page.evaluate("plantDetail('p1')")
 test('Identificação visual do sensor e fallback explícito',lambda:'FC-01' in page.locator('.sensor-id').inner_text() and page.get_by_role('button',name='Reassociar').count()==1)
 test('Sem exceções JavaScript na interface',lambda:not errors)
 print('TOTAL',total,total);browser.close()
