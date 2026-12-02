import os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.join(B,'courses/our-living-planet/laboratory/term-1/l1-snowline-secrets/activity.html'),encoding='utf8').read().split('\n')
head='\n'.join(src[:108])
head=head.replace('Snowline Secrets - Our Living Planet, Term 1 (Land), Discovery Lab L1.','The Reuse Reveal - Our Living Planet, Term 4 (Planet and People), Discovery Lab P1.')
head=head.replace('Snowline Secrets','The Reuse Reveal').replace('Term 1 practicals','Term 4 practicals').replace('Prácticas del Trimestre 1','Prácticas del Trimestre 4')
head=head.replace('</style>','.sl-claim{margin-top:var(--sp-5)}\n</style>',1)
js=open(os.path.join(B,'tools/p1-script.js'),encoding='utf8').read()
out=head+'\n'+js+'</script>\n</body>\n</html>\n'
d=os.path.join(B,'courses/our-living-planet/laboratory/term-4/p1-the-reuse-reveal'); os.makedirs(d,exist_ok=True)
open(os.path.join(d,'activity.html'),'w',encoding='utf8',newline='\n').write(out)
print(len(out))
