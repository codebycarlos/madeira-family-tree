import os,re
R='/Users/carlossalazar/Code/familia-vieira/'; P=R+'people/'
U=lambda i:f"[{i}](https://arquivo-abm.madeira.gov.pt/descriptions/{i})"
T={}
def get(i):
    if i not in T: T[i]=open(P+i+'.md',encoding='utf-8').read()
    return T[i]
def h(i,k):
    m=re.search(rf'^{k}: (.*)$',get(i).split('---\n')[1],re.M); return m and m[1]
def seth(i,k,v,after=None):
    t=get(i)
    if h(i,k) is not None: t=re.sub(rf'(?m)^{k}: .*$',lambda m:f'{k}: {v}',t,count=1)
    else:
        assert h(i,after) is not None,(i,after)
        t=re.sub(rf'(?m)^({after}: .*)$',lambda m:m[1]+f'\n{k}: {v}',t,count=1)
    T[i]=t
def disp(i): return h(i,'name').replace('[','(').replace(']',')')
def lk(i): return f'[{disp(i)}]({i}.md)'
def sub(i,a,b):
    assert a in get(i),(i,a); T[i]=get(i).replace(a,b,1)
def rep(i,r):
    c=h(i,'reports')[1:-1].split(', ')
    if r not in c: seth(i,'reports','['+', '.join(c+[r])+']')
def note(i,r,*ns):
    rep(i,r); t=get(i).rstrip('\n')
    if '\n## Notes' not in t: t+='\n\n## Notes\n'
    T[i]=t+''.join('\n- '+n for n in ns)+'\n'
def parents(i,f,m,g,recs):
    fg,mg=(g,g) if isinstance(g,str) else g
    for role,p,gr in(('father',f,fg),('mother',m,mg)):
        seth(i,role,p); seth(i,role+'_grade',gr)
    seth(i,'parent_records','['+', '.join(map(str,recs))+']')
    PL.append(i)
PL=[]
def section(i):
    out='## Parents\n\n'
    for role,L in(('father','Father'),('mother','Mother')):
        p=h(i,role); out+=f'- {L}: '+('not known.' if p=='unknown' else f'{lk(p)}. **{h(i,role+"_grade")}**.')+'\n'
    rec=re.findall(r'\d+',h(i,'parent_records'))
    if rec: out+='\nRecords for this step: '+', '.join(map(U,rec))+'.\n'
    T[i]=re.sub(r'## Parents\n.*?(?=\n## )',lambda m:out,get(i),count=1,flags=re.S)
def marry(a,b,date,place,rec,g='Probable'):
    for x,y in((a,b),(b,a)):
        seth(x,'spouse',y,'lines')
        for k,v,af in(('married',date,'spouse'),('marriage_place',place,'married'),('marriage_record',rec,'marriage_place'),('marriage_grade',g,'marriage_record')): seth(x,k,v,af)
        MS.append(x)
MS=[]
def msection(x):
    new=f"## Marriage\n\n- Spouse: {lk(h(x,'spouse'))}\n"
    if h(x,'married'): new+=f"- Date and place: {h(x,'married')}, {h(x,'marriage_place')}\n- Record: {U(h(x,'marriage_record'))}. **{h(x,'marriage_grade')}** as this person's marriage.\n"
    else: new+='- No marriage entry has been identified.\n'
    if '\n## Marriage' not in get(x): T[x]=get(x).replace('\n## Child','\n## Marriage\n\n\n## Child',1)
    T[x]=re.sub(r'## Marriage\n.*?(?=\n## )',lambda m:new,get(x),count=1,flags=re.S)
NEW=[]
def person(i,name,sp,rpt):
    assert not os.path.exists(P+i+'.md') and i not in T,i
    NEW.append(i)
    T[i]=f"""---
id: {i}
name: {name}
lines: [x]
spouse: {sp}
father: unknown
father_grade: none
mother: unknown
mother_grade: none
parent_records: []
weakest_link: Probable
reports: [{rpt}]
---

# {name}

## Parents

## Marriage

## Child on the line to Augusta

"""
    PL.append(i); MS.append(i)
def couple(a,an,b,bn,rpt): person(a,an,b,rpt); person(b,bn,a,rpt)

B='r2-rbrava'
couple('inacio-fernandes-da-silva-m1657','Inácio Fernandes da Silva','maria-de-barcelos-m1657','Maria de Barcelos',B)
couple('antonio-fernandes-parent-m1684','António Fernandes','barbara-rodrigues-parent-m1684','Bárbara Rodrigues',B)
couple('manuel-fernandes-ponte-m1634','Manuel Fernandes Ponte','ana-da-silva-m1634','Ana da Silva',B)
couple('cristovao-nogueira-m1624','Cristóvão Nogueira','maria-de-barcelos-m1624','Maria de Barcelos',B)
couple('lucas-goncalves-parent-m1624','Lucas Gonçalves','margarida-parent-m1624','Margarida [Gomes?]',B)
couple('pedro-da-silva-m1603','Pedro da Silva','catarina-de-ponte-m1603','Catarina de Ponte',B)
couple('domingos-lopes-parent-m1603','Domingos Lopes','mecia-fernandes-parent-m1603','Mecia Fernandes',B)
couple('diogo-de-ponte-parent-m1603','Diogo de Ponte','margarida-de-ponte-parent-m1603','Margarida de Ponte',B)
couple('francisco-fernandes-m1651','Francisco Fernandes','ana-marques-m1651','Ana Marques',B)
couple('antonio-goncalves-parent-m1688','António Gonçalves','maria-ferreira-parent-m1688','Maria Ferreira',B)
couple('antonio-fernandes-parent-m1651','António Fernandes','fernandes-parent-m1651','[unclear] Fernandes',B)
couple('baltazar-gomes-parent-m1651','Baltazar Gomes','pereira-parent-m1651','[Bárbara?] Pereira',B)
couple('joao-gomes-vieira-m1659','João Gomes Vieira','maria-da-silva-m1659','Maria da Silva',B)
couple('joao-de-abreu-parent-m1699','João de Abreu','luzia-rodrigues-parent-m1699','Luzia Rodrigues',B)
couple('luis-vieira-parent-m1659','Luís Vieira','maria-ferraz-parent-m1659','Maria Ferraz',B)
couple('manuel-rodrigues-parent-m1659','Manuel Rodrigues','maria-parent-m1659','Maria [unclear]',B)
couple('manuel-rodrigues-grandparent-m1738','Manuel Rodrigues','luzia-goncalves-grandparent-m1738','Luzia Gonçalves',B)
couple('gaspar-nunes-grandparent-m1738','Gaspar Nunes','maria-rodrigues-grandparent-m1738','Maria Rodrigues',B)
person('pedro-goncalves-m1571','Pedro Gonçalves','margarida-de-gois-parent-m1601',B)
N='r2-notarial'
couple('manuel-pires-parent-m1673','Manuel Pires','maria-lopes-parent-m1673','Maria Lopes',N)
couple('agostinho-da-silva-m1633','Agostinho da Silva','joana-rodrigues-m1633','Joana Rodrigues',N)
couple('manuel-rodrigues-parent-m1633','Manuel Rodrigues','isabel-lopes-parent-m1633','Isabel Lopes',N)

bb,ms='bartolomeu-de-bairros-parent-m1724','maria-soares-parent-m1724'
gg,mf='gaspar-gomes-parent-m1724','maria-ferreira-parent-m1724'
dg,la='domingos-gomes-parent-m1738','luzia-de-abreu-parent-m1738'
ml,ir='manuel-lopes-parent-m1697','isabel-rodrigues-parent-m1697'
gal,vit='manuel-fernandes-galho-parent-m1633','vitoria-rodrigues-parent-m1633'
for a in(( bb,ms,'1684-07-03','Funchal',490918),
 ('inacio-fernandes-da-silva-m1657','maria-de-barcelos-m1657','1657-10-01','Canhas',170234),
 ('cristovao-nogueira-m1624','maria-de-barcelos-m1624','1624-04-14','Calheta',126624),
 ('manuel-fernandes-ponte-m1634','ana-da-silva-m1634','1634-11-02','Canhas',170615),
 ('pedro-da-silva-m1603','catarina-de-ponte-m1603','1603-11','Ponta do Sol',602973),
 (gg,mf,'1688-11-15','Estreito',198250),
 ('francisco-fernandes-m1651','ana-marques-m1651','1651-08-17','Estreito',198957),
 (dg,la,'1699-12','Estreito',198325,'Proven'),
 ('joao-gomes-vieira-m1659','maria-da-silva-m1659','1659','Funchal',198991),
 ('pedro-goncalves-m1571','margarida-de-gois-parent-m1601','1571-01-30','Ponta do Sol',602757),
 (ml,ir,'1673-07-09','Canhas',170336),
 ('agostinho-da-silva-m1633','joana-rodrigues-m1633','1633-11-01','Canhas',170594),
 ('gomes-parent-m1614','agueda-fernandes-parent-m1614','before 1598-06','Canhas',42120),
 ('goncalves-parent-m1612','catarina-francisca-parent-m1612','before 1598-06','Canhas',42120),
 ('gaspar-afonso-parent-m1604','isabel-henriques-parent-m1604','before 1598-06','Canhas',42120),
 ('paulo-lopes-parent-m1604','beatriz-de-azeredo-parent-m1604','before 1598-06','Canhas',42120)): marry(*a)
Q='Probable'
for a in((bb,'inacio-fernandes-da-silva-m1657','maria-de-barcelos-m1657',Q,[490918]),
 (ms,'antonio-fernandes-parent-m1684','barbara-rodrigues-parent-m1684',Q,[490918]),
 ('inacio-fernandes-da-silva-m1657','manuel-fernandes-ponte-m1634','ana-da-silva-m1634',Q,[170234]),
 ('maria-de-barcelos-m1657','cristovao-nogueira-m1624','maria-de-barcelos-m1624',Q,[170234]),
 ('maria-de-barcelos-m1624','lucas-goncalves-parent-m1624','margarida-parent-m1624',Q,[126624]),
 ('manuel-fernandes-ponte-m1634','pedro-da-silva-m1603','catarina-de-ponte-m1603',Q,[170615]),
 ('ana-da-silva-m1634','paulo-lopes-parent-m1604','beatriz-de-azeredo-parent-m1604',Q,[170615]),
 ('pedro-da-silva-m1603','domingos-lopes-parent-m1603','mecia-fernandes-parent-m1603',Q,[602973]),
 ('catarina-de-ponte-m1603','diogo-de-ponte-parent-m1603','margarida-de-ponte-parent-m1603',Q,[602973]),
 (gg,'francisco-fernandes-m1651','ana-marques-m1651',Q,[198250]),
 (mf,'antonio-goncalves-parent-m1688','maria-ferreira-parent-m1688',Q,[198250]),
 ('francisco-fernandes-m1651','antonio-fernandes-parent-m1651','fernandes-parent-m1651',Q,[198957]),
 ('ana-marques-m1651','baltazar-gomes-parent-m1651','pereira-parent-m1651',Q,[198957]),
 (dg,'joao-gomes-vieira-m1659','maria-da-silva-m1659','Proven',[197863,198325,198328]),
 (la,'joao-de-abreu-parent-m1699','luzia-rodrigues-parent-m1699','Proven',[197863,198325,198328]),
 ('joao-gomes-vieira-m1659','luis-vieira-parent-m1659','maria-ferraz-parent-m1659',Q,[198991]),
 ('maria-da-silva-m1659','manuel-rodrigues-parent-m1659','maria-parent-m1659',Q,[198991]),
 ('manuel-rodrigues-parent-m1738','manuel-rodrigues-grandparent-m1738','luzia-goncalves-grandparent-m1738','Proven',[197863]),
 ('maria-da-ascensao-parent-m1738','gaspar-nunes-grandparent-m1738','maria-rodrigues-grandparent-m1738','Proven',[197863]),
 ('manuel-da-silva-m1601','pedro-goncalves-m1571','margarida-de-gois-parent-m1601',Q,[602960]),
 (ml,'manuel-pires-parent-m1673','maria-lopes-parent-m1673',Q,[170336]),
 (ir,'agostinho-da-silva-m1633','joana-rodrigues-m1633',Q,[170336]),
 ('agostinho-da-silva-m1633','manuel-rodrigues-parent-m1633','isabel-lopes-parent-m1633',Q,[170594]),
 ('joana-rodrigues-m1633',gal,vit,Q,[170594]),
 ('antonio-martins-patinha-m1654','pedro-martins-m1620','isabel-goncalves-m1620',Q,[170222]),
 ('francisca-de-jesus-m1820','manuel-da-silva-m1788','antonia-maria-m1788','Proven',[167993])): parents(*a)

# names
def rename(i,new):
    old=disp(i); seth(i,'name',new)
    T[i]=re.sub(r'(?m)^# .*$',lambda m:'# '+new,get(i),count=1)
    for f in os.listdir(P):
        k=f[:-3]
        if f'[{old}]({i}.md)' in get(k): T[k]=get(k).replace(f'[{old}]({i}.md)',f'[{disp(i)}]({i}.md)')
bd='bartolomeu-or-domingos-ferreira-de-azevedo-parent-m1705'
rename('gomes-parent-m1614','João Gomes'); rename('goncalves-parent-m1612','João Gonçalves')
rename('de-braga-parent-m1596','[Fuzarte or Juzarte?] de Braga'); rename(bd,'Francisco Ferreira de Azevedo')
rename('pedro-martins-m1620','Pedro Martins Patinha'); rename(ir,'Isabel Rodrigues (Isabel da Silva)')
rename(bb,'Bartolomeu de Bairros da Silva'); rename(ms,'Maria Soares Catanha')

# merge
DEL=['pedro-martins-patinha-parent-m1654','isabel-goncalves-parent-m1654']
for i in('pedro-martins-m1620','isabel-goncalves-m1620'): rep(i,'result-luz')
sub('pedro-martins-m1620','- The parents of António Martins Patinha (married 1654) have similar names. No report says whether they are one couple.',
 f'- **Merged couple.** António Martins (married 1654, {U(170222)}) was the son of Pedro Martins Patinha and Isabel Gonçalves. They used to have their own pages. A chapel record ({U(2762035)}, catalogue text) names Francisco Martins, husband of Pelónia Fernandes, as the son of Pedro Martins Patinha, so António and Francisco were Probably brothers. This 1620 marriage is the only one in the Canhas index with these names.\n- Another son, Manuel Martins, married Isabel Rodrigues on 12 January 1654.')
rep('pedro-martins-m1620',N); note('isabel-goncalves-m1620',N,'She was also Probably the mother of António Martins Patinha. Her husband\'s page explains why.')
note('antonio-martins-patinha-m1654',N,'The 1654 entry names his parents. That they are the couple who married in 1620 is Probable.')

# notes: rbrava
note(bb,B,'The 1684 entry shortens his father\'s first name. It was read with the help of the 1657 marriage.','He was Probably born about 1658 to 1660, because his father had remarried by April 1660.')
note(ms,B,'The 1724 entry adds "Catanha" to her name. The 1684 entry does not.')
note('inacio-fernandes-da-silva-m1657',B,f'He was a widower when he married again in April 1660 ({U(170253)}).','His parents were both dead by October 1657.')
note('maria-de-barcelos-m1657',B,'The 1657 entry says her mother was Cristóvão Nogueira\'s second wife. Both parents were dead, and came from Calheta.')
note('cristovao-nogueira-m1624',B,'He was a widower in 1624. The report does not give his parents.')
note('margarida-parent-m1624',B,'Her name is faint in the 1624 entry.')
note('manuel-fernandes-ponte-m1634',B,'The 1634 entry omits "Ponte", which was his mother\'s surname.')
note('ana-da-silva-m1634',B,'The 1634 entry names her parents as Paulo, with a blotted surname, and Beatriz de Azeredo, both dead.','This tree takes them to be Paulo Lopes and Beatriz de Azeredo of Canhas. The names and place fit, and Beatriz died in 1629. No report tests the match, so it needs a check.')
note('pedro-da-silva-m1603',B,'The day of the 1603 marriage is unclear. It is the only such couple in the Canhas and Ponta do Sol indexes.')
note(gg,B,f'The catalogue lists the baptism of his daughter Bonifácia on 6 April 1702 ({U(2917226)}). The scan has not been read.')
note('francisco-fernandes-m1651',B,'The couple needed a fourth-degree dispensation, so they were related. His parents were both dead by 1651.')
note(dg,B,f'The marriage has two entries: December 1699 ({U(198325)}) and the blessing in January 1700 ({U(198328)}).','His parents and his wife\'s parents match the four grandparents named in the 1738 marriage of their daughter.')
note(la,B,'The 1699 entry says her parents were both dead and had lived in São Bento, Ribeira Brava. The 1738 entry loosely calls the whole family natives of Estreito.')
note('joao-gomes-vieira-m1659',B,'He is "João Gomes Vieira" in 1738 and "João Gomes" in 1659 and 1699. His father\'s surname explains the difference.','He married in the Sé, Funchal. The certificate was copied into the Estreito book on 17 October 1659.')
note('joao-de-abreu-parent-m1699',B,'No marriage was found for him and Luzia Rodrigues in Ribeira Brava, Tabua or Campanário.')
note('manuel-rodrigues-parent-m1738',B,'His parents came from Arco da Calheta. They are named in the 1738 marriage of his son.')
note('maria-da-ascensao-parent-m1738',B,'Her parents are named as grandparents in the 1738 marriage of her son.')
sub('manuel-da-silva-m1601',"- His father's name is blotted. His mother lived in Tabua, and her surname is faint.","- His father's name is partly blotted. It reads \"P.º g...\", which fits Pedro Gonçalves. His parents lived in Tabua."); rep('manuel-da-silva-m1601',B)
note('pedro-goncalves-m1571',B,'The 1571 entry names no parents. It is the only marriage of a Margarida de Góis indexed before 1602.'); rep('margarida-de-gois-parent-m1601',B)
# notarial
note(ml,N,f'He was a blacksmith. Two lawsuits ({U(1207433)}, 1686, and {U(1260872)}, 1699, catalogue text only) say he and his wife Isabel Rodrigues held land inherited from her father, Agostinho da Silva.',f'An earlier report rejected {U(170336)} because the bride is Isabel da Silva. The lawsuits answer that: her father there is Agostinho da Silva too.','His parents were dead by 1673 and came from the parish of Santa Maria Madalena.')
note(ir,N,'She is Isabel da Silva in the 1673 marriage and Isabel Rodrigues in the 1697 marriage of her son. The husband and father match, and her mother was a Rodrigues. The match is Probable because it rests on catalogue text.','She was dead by January 1697. The 1699 lawsuit names her, perhaps from an older deed.')
note('joana-rodrigues-m1633',N,'Her parents, Manuel Fernandes and Vitória Rodrigues, were both dead. They are Probably Manuel Fernandes Galho and his wife, whose son António married six days later on the same page.')
rep(gal,N);rep(vit,N)
note('amaro-de-abreu-m1686',N,f'He was a carpenter. A 1780 list of absent heirs ({U(2878792)}, catalogue text) names a son, Baltazar de Sousa. That was also the name of his wife\'s father.')
note('maria-de-sousa-m1686',N,f'She left a chapel, a will with yearly masses ({U(2761999)}, 1737-1805, catalogue text). The will has not been read.')
# leads1600
L='r2-leads1600'; bk=U(42120); lst=f'The marriage is in a list copied on 16 June 1598 ({bk}, f. 9-9v). It gives no date and no parents.'
sub('joao-gomes-jardim-m1614','- The 1614 entry omits','- The 1614 entry names his father as João Gomes, already dead. An earlier reading had Pedro as an option.\n- The 1614 entry omits')
note('joao-gomes-jardim-m1614',L,'Ana Vieira died in October 1624, which fits his remarriage four months later.')
note('gomes-parent-m1614',L,lst,'His first name is João, not Pedro. Two burial entries agree with the 1614 marriage.',f'He was dead by 8 December 1600, when his son António was buried aged 17 or 18 ({bk}, f. 56v). António was born about 1582 or 1583.')
note('agueda-fernandes-parent-m1614',L,lst,f'Probable death: 3 January 1617, as the widow of João Gomes ({bk}, f. 67).')
note('ana-vieira-m1614',L,f'Probable death: 16 October 1624. Her husband was executor and she left two daughters ({bk}, f. 71v).')
for i in('goncalves-parent-m1612','catarina-francisca-parent-m1612','isabel-henriques-parent-m1604'): note(i,L,lst)
T['isabel-henriques-parent-m1604']=get('isabel-henriques-parent-m1604').rstrip()+'\n- She was dead by 1601, when her husband remarried.\n'
note('gaspar-afonso-parent-m1604',L,lst,f'His second wife was Francisca Pires (married 1601, {U(170485)}), who died in 1609.',f'Probable death: 30 March 1613. He drowned at Ponta do Sol and was buried in Canhas ({bk}, f. 65).')
note('paulo-lopes-parent-m1604',L,lst+' His surname is blotted there.','He was alive in March 1629, when he made a joint will with his wife.')
note('beatriz-de-azeredo-parent-m1604',L,lst+' The catalogue gives her husband as Dinis Pires, which is a mistake.',f'Probable death: 15 March 1629. She made a joint will with her husband ({bk}, f. 77v).')
note('frutuoso-anes-parent-m1596',L,f'He is Probably the "Frutuoso Enes" in an undated death list ({bk}, f. 80-80v).')
note('cecilia-fernandes-parent-m1596',L,f'Probable death: 27 September 1597. The entry calls her the wife of Frutuoso Anes "do Pouso" and mentions a will ({bk}, f. 54).')
note('helena-gomes-parent-m1619',L,f'Probable death: 14 August 1603 ({bk}, f. 57v).')
note('maria-vieira-m1598',L,f'Probable death: 15 January 1618 ({bk}, f. 62v).')
note('antonio-enes-m1598',L,f'Probable death: 28 June 1632. A daughter, Maria Vieira, was among his executors ({bk}, f. 76v).')
note('domingos-de-braga-m1596',L,'His parents had lived in São Vicente.',f'Probable death: 31 December 1624, though the year is partly faint. He left a third of his goods to his wife and then to his daughter Isabel ({bk}, f. 72).')
sub('de-braga-parent-m1596','- The report reads his first name as "Juzarte", with doubt. He was dead by 1596.','- His first name is uncertain: Fuzarte or Juzarte. He was dead by 1596, and had lived in São Vicente.'); rep('de-braga-parent-m1596',L)
note('maria-goncalves-parent-m1596',L,'She had lived in São Vicente.')
note('manuel-fernandes-braga-m1624',L,f'A daughter, Maria, was baptised in February 1629 ({U(42081)}, image 35).')
note('bento-henriques-m1604',L,'He acted as notary in Canhas from about 1616 to 1624.')
# baptisms
C='r2-canhas-bapt'; b2,b3=U(42092),U(42119)
def bap(i,d,b,im,extra=''): note(i,C,f'Probable baptism: {d}, Canhas ({b}, image {im}).'+(' '+extra if extra else ''))
bap('inacio-vieira-m1704','30 April 1674',b2,206)
bap('manuel-vieira-croro-m1701','13 August 1671',b2,191,'This is the baptism of the groom of 1701. It does not settle whether he is Manuel Vieira Croró.')
note('inacio-vieira-parent-m1704',C,'The baptisms of his children Manuel (1671), Inácio (1674) and Maria (1681) call him Inácio Fernandes Vieira.','Manuel\'s godfather was a Manuel Fernandes Vieira of Ponta do Sol. This hints at Inácio\'s origin, but no kinship is stated.')
bap('isabel-vieira-m1704','7 April 1685',b3,39)
bap('maria-vieira-m1701','22 September 1682',b3,15,'This is the baptism of the bride of 1701, daughter of Inácio de Gouveia and Ana da Silva.')
bap('inacio-de-gouveia-m1674','15 September 1647',b2,54,'It names António Barreto and Domingas Fernandes as his parents.')
note('antonio-barreto-parent-m1688',C,f'The 1647 baptism of his son Inácio ({b2}, image 54) reads "Ant.º", which supports António rather than Fernando.')
bap('jose-ferreira-de-azevedo-m1705','3 January 1685',b3,38,'It names his father as Francisco Ferreira de Azevedo.')
note(bd,C,f'Earlier reports read his first name in the 1705 marriage as Bartolomeu or Domingos. The 1685 baptism of José ({b3}, image 38) has Francisco. The page address keeps the old reading.')
bap('maria-de-ponte-m1705','5 February 1679',b2,238)
bap('manuel-de-ponte-m1678','15 March 1649',b2,62,'It names Manuel de Ponte and Bárbara Vieira, which supports Bárbara Vieira as his mother.')
T['manuel-de-ponte-m1678']=get('manuel-de-ponte-m1678').rstrip()+'\n- A 1682 baptism gives him the byname "o pé de bolo" (last word fairly clear), the same as his father. This supports the link to the 1645 couple without relying on the names.\n'
note('manuel-de-ponte-m1645',C,f'A baptism of 17 March 1652 gives him the byname "o pé de bolo" ({b2}, image 80). The last word is fairly clear.')
note('manuel-rodrigues-loreto-o-moco-m1642',C,'The 1642 marriage omits "Loreto". Baptisms of 1649 and 1651 call him Manuel Rodrigues "Loretinho", husband of Leonor Fernandes, so the match is now a stronger Probable.')
bap('manuel-rodrigues-loreto-m1677','17 June 1649',b2,65)
bap('antonia-vieira-m1676','23 June 1649',b2,65,'The day is fairly clear.')
note('simao-vieira-m1633',C,'Other children: Simão, baptised 1645, and Filipa, baptised 1648. Filipa was also the name of his wife\'s mother.')
bap('isabel-da-luz-m1668','15 September 1644',b2,33)
bap('maria-de-ponte-da-silva-m1703','2 February 1669',b2,178,'This is a weak match: she would have been 34 at marriage, and a younger sister could have had the same name. The entry calls her father Pedro da Silva da Feiteira.')
bap('manuel-goncalves-alho-m1697-francisca','26 December 1673',b2,205)
bap('isabel-vieira-m1703','13 February 1674',b2,205)
bap('francisca-fernandes-m1697','8 October 1675',b2,214)
bap('maria-da-silva-m1697','25 September 1676',b2,224)
bap('isabel-henriques-m1715','20 April 1690',b3,100)
bap('manuel-rodrigues-das-cruzes-m1703','22 August 1673',b2,203,'It names João Rodrigues and Leonor Fernandes.')
note('manuel-lopes-da-silva-m1697',C,'Two baptisms could be his: 9 October 1673 (mother Isabel Rodrigues da Silva) and 2 October 1675 (mother Isabel Rodrigues). Neither is accepted yet.')
note('jose-or-joao-rodrigues-bacalhau-parent-m1703',C,f'The 1673 baptism matched to the groom ({b2}, image 203) names his father as João. That favours the 1671 couple, but nobody has reread the 1703 entry, so the marriage stays out.')
# pita
K='r2-pita-bapt1'
note('antonio-pita-m1571',K,f'Two baptisms in Ponta do Sol name him and Maria Afonso as a couple ({U(23990)}): Matias, 2 March 1588 (image 53), and Josep, 27 March 1591 (image 72). A daughter baptised on 12 March 1581 (image 19) is Probably theirs. That entry does not name the mother.','The match with the March 1571 marriage stays Probable. The baptisms name no grandparents.')
note('maria-afonso-m1571',K,'The Ponta do Sol baptisms of Matias (1588) and Josep (1591) name her and António Pita as the parents.')
note('diogo-fernandes-pita-m1616',K,'His baptism was not found in Ponta do Sol between April 1579 and February 1601.')
# deaths
D='r2-deaths'; f='francisca-de-jesus-m1820'
seth(f,'born','about 1799','lines'); seth(f,'died','1870-06-30, Canhas','marriage_grade')
sub(f,'- The report grades the records in this branch but does not say which spouse each earlier couple belongs to. This placement follows the surname or elimination, so it is graded no higher than Probable.',
 f'- Her death entry, 30 June 1870 at Lombo da Piedade ({U(5992)}, no. 44, images 26-27), says she was 71 and the widow of António da Silva Coelho. It names her parents as Manoel da Silva de Jesus, of Canhas, and Antónia Maria, of Ponta do Sol. This matches the 1820 marriage, so the step is now Proven.\n- She left three living children and no will.'); rep(f,D)
note('antonio-coelho-m1820',D,'He was dead by 30 June 1870, when his widow died.')
note('antonia-maria-m1788',D,'Her daughter\'s 1870 death entry says she came from Ponta do Sol. The 1820 marriage says everyone was from Canhas. The part of the 1788 entry about her has not been checked for this.')
note('manuel-da-silva-m1788',D,'His daughter\'s 1870 death entry calls him Manoel da Silva de Jesus.')
note('maria-da-silva-m1832',D,f'She is not the Maria da Silva, widow of José Coelho, who died on 7 October 1870. That woman had other parents and fits a marriage of 1825 ({U(168163)}).')
for i in('joao-coelho-m1819','ana-pita-m1819'): note(i,'r2-coelho-deaths','No death entry was found in the Canhas margins from January 1865 to July 1870. One would name the parents and settle which marriage is right.')
# luz
Z='r2-luz1807-bapt'; j='joao-filipe-vieira-m1761'
for i in(j,'maria-da-luz-m1761','antonio-vieira-da-luz-m1807'): rep(i,'r2-luz1807')
note(j,Z,f'Baptisms now explain the reversed name. Manuel (1762, {U(48627)}, image 424) names the grandparents of the 1761 couple. José (1764, same book, images 484-485) calls the father "Filippe João". All were at Lombo da Piedade, Canhas.','The match with the 1807 parents stays Probable. One report calls it Proven, but the 1764 and 1780 baptisms name no grandparents, and nothing explains why the 1807 entry says Ponta do Sol. Ponta do Sol baptisms have not been searched.')
note('antonio-vieira-da-luz-m1807',Z,f'Probable baptism: 14 December 1780, Canhas, born 10 December ({U(42493)}, image 001v). The parents are "João Felippe" and Maria da Luz, of Lombo da Piedade.','He lived at Lombo da Piedade in 1812 and 1817, and those entries call him a native of Canhas.')
note('manuel-de-amil-m1693','r2-will-candelaria','The 1693 will of D. Maria da Candelária promised freedom to a "Manoel the elder" when her husband died. Her husband died on 18 September 1708. That this was our Manuel is only Possible.')
note('maria-mother-of-manuel-de-amil','r2-will-candelaria','She is not the young Maria freed in the 1693 will of D. Maria da Candelária. That Maria was alive in March 1693, after Manuel\'s mother had died.')

for i in set(PL): section(i)
for i in os.listdir(P): get(i[:-3])
for i in DEL: T.pop(i)
# children, lines
kids={}
real=[i for i in T if T[i].startswith('---\n') and i!='carlos-vieira']
for i in real:
    for r in('father','mother'):
        p=h(i,r)
        if p!='unknown': kids.setdefault(p,[]).append(i)
order=['pita','coelho','chacha','gaspar']
touched=set(NEW)|{'pedro-martins-m1620','isabel-goncalves-m1620',gal,vit,'paulo-lopes-parent-m1604','beatriz-de-azeredo-parent-m1604'}
yr=lambda i:(re.search(r'\d{4}',h(i,'married') or '') or re.search(r'\d{4}',i))[0]
for i in touched:
    k=sorted(kids[i],key=yr); hd='## Child on the line to Augusta' if len(k)==1 else '## Children on the lines to Augusta'
    T[i]=re.sub(r'## Child(?:ren)? on the lines? to Augusta\n.*?(?=\n## |\Z)',lambda m:hd+'\n\n'+''.join(f'- {lk(x)}\n' for x in k),get(i),count=1,flags=re.S)
ch=True
while ch:
    ch=False
    for i in real:
        if i not in kids or i in('antonia-pita-1903','francisco-vieira-cha-cha-1901'): continue
        cur=[] if h(i,'lines')=='[x]' else h(i,'lines')[1:-1].split(', ')
        s=set(cur)
        for k in kids[i]:
            v=h(k,'lines')
            if i in touched or h(i,'lines')=='[x]' or i in('antonio-martins-parent-m1620','isabel-gomes-parent-m1620','gregorio-alvares-parent-m1620','joana-parent-m1620'):
                if v not in('[]','[x]'): s|=set(v[1:-1].split(', '))
        if s!=set(cur): seth(i,'lines','['+', '.join(o for o in order if o in s)+']'); ch=True
for i in set(MS)|{gal,vit}: msection(i)
for i in T: T[i]=re.sub(r'\n{3,}','\n\n',T[i])if i in touched else T[i]
for i,t in T.items(): open(P+i+'.md','w',encoding='utf-8').write(t.rstrip('\n')+'\n' if i in touched else t)
for i in DEL: os.remove(P+i+'.md')
# lines & story
def ed(f,*prs):
    t=open(R+f,encoding='utf-8').read()
    for a,b in prs: assert t.count(a)==1,(f,a,t.count(a)); t=t.replace(a,b)
    open(R+f,'w',encoding='utf-8').write(t)
ed('lines/coelho.md',('married in 1761, is Probable.',"married in 1761, is Probable. Baptisms of 1762, 1764 and 1780 make it stronger, but none ties António to the 1761 couple by naming his grandparents."),
 ('- **Two early marriages are not placed.** The report lists 170594 (1633) and 170224 (1654) but does not say who their child on this line was.',
  '- **Two lawsuits opened a new branch.** They Probably identify the parents of Manuel Lopes and Isabel Rodrigues, whose son married in 1697. That gives the 1633 marriage 170594 a place.\n- **One early marriage is not placed.** The report lists 170224 (1654) but does not say who the child on this line was.'))
ed('lines/gaspar.md',('The steps to them are Probable.\n','The steps to them are Probable.\n- **Four new branches start from the 1724 and 1738 marriages.** They lead through Canhas, Calheta, Estreito de Câmara de Lobos, Funchal and Ribeira Brava. The grandparents named in 1738 are Proven for that step. The couples above them are Probable.\n- **The earliest marriage is from 1571.** Pedro Gonçalves and Margarida de Góis married in Ponta do Sol that January. The match is Probable.\n'))
ed('lines/pita.md',('They married in Canhas in May 1596.','They married in Canhas in May 1596. Domingos\'s parents had lived in São Vicente.'),
 ('Their own marriage, in March 1571, is a Probable match.','Their own marriage, in March 1571, is a Probable match. They baptised children in Ponta do Sol in 1588 and 1591.'))
ed('stories/the-surname.md',('- **Português:**','- **o pé de bolo:** Manuel de Ponte, father and son. The last word is fairly clear.\n- **Português:**'))
ed('stories/maria-and-slavery.md',('the will names no wife or mother. No record found says he was freed.','the will names no wife or mother. It frees him only "da sua parte", which seems to mean her share in him. The copied parts of her husband\'s will mention no slave. No record found says he was freed.'),
 ('She died in 1704.','She died in January 1704, in her master\'s house. Her death entry says she "was" a slave, so she had Probably been freed.'))
print(len(NEW),'new')
