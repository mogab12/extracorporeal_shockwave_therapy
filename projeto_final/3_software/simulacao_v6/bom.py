"""Lista de compras com preços pesquisados em 19/10/2026. USD a R$ 5,07 (renovainvest, 19/10/2026).
est=True marca valores estimados pela equipe (sem preço lido em loja)."""
USD = 5.07
UH = 198.28   # R$/h de usinagem (referência: pregão Pref. Iomerê/SC, 2026)
# (grupo, item, {cfg: (qtd, preço_unit)}, fonte, url, est)
I = [
 ('Console','Fonte CA/CC',
  {'REF':(1,294.83),'OTM':(1,157.50),'ECO':(1,77.23)},
  'REF: Mean Well LPS-100-48 (41–56 V) · OTM: Mean Well MPM-30-24, médica 2×MOPP · ECO: genérica MS-150-24',
  ['https://www.meanwellbrasil.com.br/fontes-acdc/fonte-chaveada-acdc-saida-unica-48v-2-1a-100-8w',
   'https://www.meanwellbrasil.com.br/fontes-acdc/fonte-medica-verde-encapsulada-para-b-24v-10-3a-31w-2xmopp',
   'https://www.usinainfo.com.br/fonte-colmeia/fonte-chaveada-colmeia-24v-5a-120w-real-3a-bivolt-mx120-5735.html'],False),
 ('Console','Capacitor de barramento',
  {'REF':(1,13.51),'OTM':(2,3.49),'ECO':(2,3.49)},
  'REF: 4700 µF/63 V Acel · OTM/ECO: 2× 4700 µF/35 V','https://www.soldafria.com.br/capacitor-eletrolitico-4700uf-x-35v',False),
 ('Console','MOSFET S1, S2',
  {'REF':(2,2.59*USD),'OTM':(2,3.99),'ECO':(2,3.99)},
  'REF: IRFB4110 100 V (Tayda, importado) · OTM/ECO: IRF3205 55 V','https://www.soldafria.com.br/transistor-irf3205',False),
 ('Console','Diodos D1, D2 (MUR860)',{'REF':(2,2.50),'OTM':(2,2.50),'ECO':(2,2.50)},'Soldafria','https://www.soldafria.com.br/diodo-mur860-stta806d',False),
 ('Console','Gate driver IR2110',{'REF':(1,28.00),'OTM':(1,28.00),'ECO':(1,28.00)},'Baú da Eletrônica','https://www.baudaeletronica.com.br/produto/circuito-integrado-ir2110.html',False),
 ('Console','Comparador LM311',{'REF':(1,2.39),'OTM':(1,2.39),'ECO':(1,2.39)},'Soldafria','https://www.soldafria.com.br/circuito-integrado-lm311',False),
 ('Console','Shunt 4× 0,10 Ω 5 W (25 mΩ)',{'REF':(4,0.89),'OTM':(4,0.89),'ECO':(4,0.89)},'Soldafria','https://www.soldafria.com.br/resistor-de-0r10-5-5w-mr-pt-pr-dr',False),
 ('Console','Raspberry Pi Pico',{'REF':(1,39.90),'OTM':(1,39.90),'ECO':(1,39.90)},'MakerHero','https://www.makerhero.com/produto/raspberry-pi-pico/',False),
 ('Console','Relé K1 (descarga)',{'REF':(1,10.01),'OTM':(1,10.01),'ECO':(1,10.01)},'Usinainfo','https://www.usinainfo.com.br/rele-arduino/modulo-rele-5v-10a-1-canal-com-optoacoplador-para-esp32-e-arduino-2533.html',False),
 ('Console','Dissipador TO-220',{'REF':(2,2.79),'OTM':(2,2.79),'ECO':(2,2.79)},'Soldafria (esgotado)','https://www.soldafria.com.br/dissipador-18300130-com-furo-para-to-220-k6439-p-3701.html',False),
 ('Console','PCB (5 un.)',{'REF':(1,2*USD),'OTM':(1,2*USD),'ECO':(1,2*USD)},'JLCPCB, sem frete','https://jlcpcb.com/ads/pcb-manufacturer-comparison',False),
 ('Console','Interface',{'REF':(1,83.18),'OTM':(1,83.18),'ECO':(1,25.39+10.03)},
  'REF/OTM: TFT 1,8" + encoder · ECO: OLED 0,96" + encoder KY-040',
  ['https://www.usinainfo.com.br/modulos-para-arduino/display-tft-lcd-18-spi-128x160-st7735s-com-encoder-rotativo-ec11-9329.html',
   'https://www.usinainfo.com.br/display-arduino/display-oled-096-i2c-128x64-branco-5366.html'],False),
 ('Console','Botão de emergência',{'REF':(1,11.35),'OTM':(1,11.35),'ECO':(1,11.35)},'Usinainfo','https://www.usinainfo.com.br/interruptores-e-pulsadores/botao-de-emergencia-com-trava-660v-10a-cogumelo-22mm-na-e-nf-lay37-8805.html',False),
 ('Console','Pedal de disparo',{'REF':(1,20.75),'OTM':(1,20.75)},'Usinainfo','https://www.usinainfo.com.br/componentes-eletricos/pedal-eletrico-interruptor-127v220v-10a-nanf-4476.html',False),
 ('Console','Entrada CA com chave e fusível',{'REF':(1,8.38),'OTM':(1,8.38),'ECO':(1,8.38)},'Usinainfo','https://www.usinainfo.com.br/componentes-eletricos/tomada-femea-com-interruptor-e-porta-fusivel-para-impressora-3d-e-cnc-250vac-10a-4893.html',False),
 ('Console','Gabinete',{'REF':(1,108.87),'OTM':(1,108.87)},'Caixa Patola PB-150 (ECO: impresso em PETG)','https://www.usinainfo.com.br/caixas-patola/caixa-patola-pb-150-para-montagem-100-x-150-x-214-mm-3882.html',False),
 ('Console','Conector Mike 4 vias',{'REF':(1,15.03),'OTM':(1,15.03),'ECO':(1,15.03)},'Usinainfo (2 pinos por polo)','https://www.usinainfo.com.br/conectores-e-adaptadores/conector-mike-gx15-4-vias-macho-e-femea-6142.html',False),
 ('Console','Cabo de potência 1,5 mm² (4 m)',{'REF':(4,2.50),'OTM':(4,2.50),'ECO':(4,2.50)},'Mult Comercial','https://www.multcomercial.com.br/fios-e-cabos/cabinho-flexivel/flex-1-50mm-16-awg.html',False),
 ('Console','Cabo blindado 4×26 AWG (2 m)',{'REF':(2,4.99),'OTM':(2,4.99),'ECO':(2,4.99)},'Soldafria','https://www.soldafria.com.br/cabo-manga-4-vias-26awg-com-blindagem-metro',False),
 ('Peça de mão','Fio esmaltado AWG 18 (≈30 m)',{'REF':(1,100.0),'OTM':(1,100.0),'ECO':(1,100.0)},'estimativa; Remington vende a partir de US$ 13 (2 oz)','https://www.remingtonindustries.com/magnet-wire/magnet-wire-18-awg-9-spool-sizes/',True),
 ('Peça de mão','Carcaça e polos',{'REF':(2,UH),'OTM':(2,UH),'ECO':(1,40.0)},
  'REF/OTM: aço 1020 usinado (~2 h) · ECO: eletroduto + arruelas DIN 9021 (estimativa)',
  ['https://alertalicitacao.com.br/!licitacao/DMSC-8558193','https://www.parafusofacil.com.br/arruelas/arruela-aba-larga/'],True),
 ('Peça de mão','Projétil, transmissor e tubo-guia',{'REF':(2,UH),'OTM':(2,UH),'ECO':(1.5,UH)},'usinagem (~2 h; ECO ~1,5 h cortando eixo temperado)','https://alertalicitacao.com.br/!licitacao/DMSC-8558193',True),
 ('Peça de mão','Ponteiras',{'REF':(1.5,UH),'OTM':(1.5,UH),'ECO':(0.5,UH)},'usinagem: 4 ponteiras (~1,5 h) · ECO: 1 ponteira Ø15','https://alertalicitacao.com.br/!licitacao/DMSC-8558193',True),
 ('Peça de mão','Mola de retorno',{'REF':(1,100.0),'OTM':(1,100.0),'ECO':(1,46.61)},
  'REF/OTM: bronze sob encomenda (cotar) · ECO: kit de molas de aço 200 peças',
  'https://www.usinainfo.com.br/robotica-educacional/kit-de-molas-para-robotica-200-pecas-mola-de-compressao-e-extensao-para-projetos-diy-5160.html',True),
 ('Peça de mão','Corpo impresso (PETG 1 kg)',{'REF':(1,89.90),'OTM':(1,89.90),'ECO':(1,89.90)},'3D Fila','https://3dfila.com.br/produto/filamento-eco-petg-xt/',False),
 ('Peça de mão','Ventilador 30 mm 12 V',{'REF':(1,14.21),'OTM':(1,14.21),'ECO':(1,14.21)},'Usinainfo','https://www.usinainfo.com.br/coolers-para-pc/mini-cooler-12v-30x30mm-para-projetos-6202.html',False),
 ('Peça de mão','NTC 10 k',{'REF':(1,0.69),'OTM':(1,0.69),'ECO':(1,0.69)},'Soldafria','https://www.soldafria.com.br/termistor-ntc-10k-5mm-mf11',False),
 ('Peça de mão','Sensor de posição TCRT5000 (2 un.)',{'REF':(1,4.39),'OTM':(1,4.39),'ECO':(1,4.39)},'Usinainfo','https://www.usinainfo.com.br/sensor-de-linha-arduino/sensor-reflexivo-infravermelho-tcrt5000-kit-com-2-unidades-2792.html',False),
 ('Suporte','Braço articulado',{'REF':(1,209.94),'OTM':(1,209.94)},'KaBuM (Neewer 11")','https://www.kabum.com.br/produto/943978/neewer-braco-articulado-11-1-4-20-com-clamp-anti-torcao',False),
 ('Suporte','Célula de carga 5 kg + HX711',{'REF':(1,27.93+7.51),'OTM':(1,27.93+7.51),'ECO':(1,27.93+7.51)},'Usinainfo','https://www.usinainfo.com.br/busca/celula-de-carga',False),
]
def totals():
    T={c:{'Console':0,'Peça de mão':0,'Suporte':0,'est':0,'total':0} for c in ('REF','OTM','ECO')}
    for g,name,q,src,url,est in I:
        for c,(n,p) in q.items():
            v=n*p; T[c][g]+=v; T[c]['total']+=v
            if est: T[c]['est']+=v
    return T
if __name__=='__main__':
    import json
    T=totals()
    for c,t in T.items(): print(c,{k:round(v,2) for k,v in t.items()})
    json.dump(T,open('bom_totals.json','w'),indent=1)
