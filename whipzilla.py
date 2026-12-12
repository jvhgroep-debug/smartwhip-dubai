"""Insert Whipzilla using the site's existing product-card markup and styles."""
from pathlib import Path
from urllib.parse import quote
import re
root=Path(__file__).parent/'dist'
content={
'en':('CULINARY COLLECTION','Culinary N2O cylinder for whipped cream and culinary foams.','Order via WhatsApp','Hello, I would like to order through Smartwhip Dubai.\nProduct: Whipzilla Original\nPrice: AED 995 per cylinder\nQuantity: 1\nDelivery location in Dubai:\nPayment: cash on delivery\nPlease confirm stock, equipment compatibility, delivery time, delivery fees and total.'),
'nl':('CULINAIR ASSORTIMENT','Culinaire N2O-cilinder voor slagroom en culinaire schuimen.','Bestel via WhatsApp','Hallo, ik wil bestellen via Smartwhip Dubai.\nProduct: Whipzilla Original\nPrijs: AED 995 per cilinder\nAantal: 1\nBezorglocatie in Dubai:\nBetaling: contant bij bezorging\nGraag voorraad, compatibiliteit, bezorgtijd, bezorgkosten en totaal bevestigen.'),
'fr':('COLLECTION CULINAIRE','Bouteille de N2O culinaire pour la chantilly et les mousses culinaires.','Commander sur WhatsApp','Bonjour, je souhaite commander via Smartwhip Dubai.\nProduit : Whipzilla Original\nPrix : AED 995 par bouteille\nQuantité : 1\nAdresse de livraison à Dubaï :\nPaiement : espèces à la livraison\nMerci de confirmer le stock, la compatibilité, le délai, les frais de livraison et le total.')}
for lang,(tag,desc,cta,message) in content.items():
 p=root/('' if lang=='en' else lang)/'index.html'
 s=p.read_text()
 s=re.sub(r'<!-- WHIPZILLA START -->.*?<!-- WHIPZILLA END -->','',s,flags=re.S)
 card=f'''<!-- WHIPZILLA START --><article class="product" id="whipzilla"><span class="tag">{tag}</span><div class="product-visual"><img src="/assets/whipzilla-packshot.webp" alt="Whipzilla Original — bottle and box" width="1254" height="1254" loading="lazy"></div><h3>Whipzilla Original</h3><p>{desc}</p><div class="price">AED 995</div><a class="btn" href="https://wa.me/31684227916?text={quote(message)}">{cta}</a></article><!-- WHIPZILLA END -->'''
 assert '<div class="products">' in s
 p.write_text(s.replace('<div class="products">','<div class="products">'+card,1))
print('Standard Whipzilla product card first in EN/NL/FR. Existing CSS unchanged.')
