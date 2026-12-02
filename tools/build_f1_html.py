import os,re
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.join(B,'courses/our-living-planet/laboratory/term-1/l1-snowline-secrets/activity.html'),encoding='utf8').read().split('\n')
head='\n'.join(src[:108])  # through <script type="module">
head=head.replace('Snowline Secrets - Our Living Planet, Term 1 (Land), Discovery Lab L1.','Catchment in a Cloudburst - Our Living Planet, Term 2 (Freshwater), Discovery Lab F1.')
head=head.replace('Snowline Secrets','Catchment in a Cloudburst').replace('Term 1 practicals','Term 2 practicals').replace('Prácticas del Trimestre 1','Prácticas del Trimestre 2')
head=head.replace('</style>','.sl-drop{margin-top:var(--sp-5)}\n</style>',1)
js=open(os.path.join(B,'tools/f1-script.js'),encoding='utf8').read()
out=head+'\n'+js+'</script>\n</body>\n</html>\n'
d=os.path.join(B,'courses/our-living-planet/laboratory/term-2/f1-catchment-in-a-cloudburst'); os.makedirs(d,exist_ok=True)
open(os.path.join(d,'activity.html'),'w',encoding='utf8',newline='\n').write(out)
print(len(out))
