"""Keep the featured Whipzilla product first on each localized homepage."""
from pathlib import Path
from urllib.parse import quote
import re
root=Path(__file__).parent/'dist'
content={
'en':('FEATURED PRODUCT','Culinary N2O cylinder for whipped cream and culinary foams. Confirm equipment compatibility before ordering.','Order Whipzilla via WhatsApp','Hello, I would like to order through Smartwhip Dubai.\nProduct: Whipzilla Original\nPrice: AED 995 per cylinder\nQuantity: 1\nUse: culinary\nDelivery location in Dubai:\nPayment: cash on delivery\nPlease confirm stock, equipment compatibility, delivery time, delivery fees and total.'),
'nl':('UITGELICHT PRODUCT','Culinaire N2O-cilinder voor slagroom en culinaire schuimen. Controleer vóór bestellen of de cilinder geschikt is voor je apparatuur.','Bestel Whipzilla via WhatsApp','Hallo, ik wil bestellen via Smartwhip Dubai.\nProduct: Whipzilla Original\nPrijs: AED 995 per cilinder\nAantal: 1\nGebruik: culinair\nBezorglocatie in Dubai:\nBetaling: contant bij bezorging\nGraag voorraad, compatibiliteit, bezorgtijd, bezorgkosten en totaal bevestigen.'),
'fr':('PRODUIT À LA UNE','Bouteille de N2O culinaire pour la chantilly et les mousses culinaires. Vérifiez la compatibilité avec votre équipement avant de commander.','Commander Whipzilla sur WhatsApp','Bonjour, je souhaite commander via Smartwhip Dubai.\nProduit : Whipzilla Original\nPrix : AED 995 par bouteille\nQuantité : 1\nUsage : culinaire\nAdresse de livraison à Dubaï :\nPaiement : espèces à la livraison\nMerci de confirmer le stock, la compatibilité, le délai, les frais de livraison et le total.')}
for lang,(tag,desc,cta,message) in content.items():
 p=root/('' if lang=='en' else lang)/'index.html'
 s=p.read_text()
 original_headings={'en':'Cream Chargers &amp;<br><em>Laughing Gas Dubai.</em>','nl':'Slagroompatronen &amp;<br><em>Lachgas in Dubai.</em>','fr':'Cartouches de crème &amp;<br><em>Gaz hilarant à Dubaï.</em>'}
 s=re.sub(r'<h1[^>]*>.*?</h1>',lambda _: '<h1>'+original_headings[lang]+'</h1>',s,count=1,flags=re.S)
 s=re.sub(r'<!-- WHIPZILLA START -->.*?<!-- WHIPZILLA END -->','',s,flags=re.S)
 card=f'''<!-- WHIPZILLA START --><article class="product whipzilla-feature" id="whipzilla"><div class="whipzilla-image"><img src="/assets/whipzilla-original.webp" alt="Whipzilla Original N2O — AED 995" width="1024" height="1536" loading="lazy"></div><div class="whipzilla-info"><span class="tag">{tag}</span><h3>Whipzilla Original</h3><p>{desc}</p><div class="price">AED 995</div><a class="btn" href="https://wa.me/31684227916?text={quote(message)}">{cta}</a></div></article><!-- WHIPZILLA END -->'''
 assert '<div class="products">' in s
 s=s.replace('<div class="products">','<div class="products">'+card,1)
 p.write_text(s)
css=root/'style.css'
s=re.sub(r'/\* WHIPZILLA START \*/.*?/\* WHIPZILLA END \*/','',css.read_text(),flags=re.S)
s+='''\n/* WHIPZILLA START */
.whipzilla-feature{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:40px;padding:32px;border-color:#e9c36166}
.whipzilla-feature:hover{transform:none}.whipzilla-image{width:100%;max-width:330px;margin:auto}.whipzilla-image img{display:block;width:100%;height:auto;border-radius:8px}.whipzilla-feature .tag{font-size:14px;letter-spacing:1px}.whipzilla-feature h3{font-size:clamp(28px,3vw,40px);margin-top:16px}.whipzilla-feature p{font-size:16px}.whipzilla-feature .price{font-size:36px}.whipzilla-feature .btn{font-size:16px;letter-spacing:0;white-space:normal;text-align:center}
@media(max-width:800px){.whipzilla-feature{display:block;padding:28px}.whipzilla-image{max-width:none;height:240px;display:flex;align-items:center;justify-content:center}.whipzilla-image img{width:auto;height:220px;max-width:100%;object-fit:contain}.whipzilla-feature h3{font-size:25px;margin:20px 0 6px}.whipzilla-feature .price{font-size:24px}.whipzilla-feature p{font-size:14px}.whipzilla-feature .btn{padding-inline:12px;font-size:14px}}
/* WHIPZILLA END */\n'''
css.write_text(s)
print('Whipzilla first on EN/NL/FR homepages at AED 995 with localized WhatsApp messages.')
