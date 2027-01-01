s=open('gen.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("GG='r2-gaspar-gen2'","AP='r2-augusta-parents',WA='r2-will-amil',FL='r2-florenca',PG='r2-pita-goncalo',NP='r2-noronha-pita',FU='r2-funchal',GG='r2-gaspar-gen2'")
i=s.index("C('1966'"); j=s.index('\n',i); l=s[i:j]; s=s[:i]+l.replace("('=1930','B'),''","('=1930','B'),'AP'")+s[j:]
assert "'AP'" in s[i:j+8]
r("('Manuel Fernandes Rocha','Isabel Dias','R'),'P1 AM'","('=1662r','R'),'P1 AM WA FU'")
r("C('1688','1688'","""C('1662r','1662-07',CA,'170269','R','Manuel Fernandes Rocha',('?','Inês Fernandes','R'),'Isabel Dias',('=1624r','R'),'WA')
C('1624r','1624-11-11',CA,'170561','R','Manuel Fernandes Braga',('=1596','R'),'Ana Dias',('[Gonçalo?] Lopes','Antónia Dias','B','R'),'WA')
C('1596','1596-05-30',CA,'170479','R','Domingos de Braga',('[Juzarte?] de Braga','Maria Gonçalves','B','R'),'Leonor Fernandes',('Frutuoso Anes','Cecília Fernandes','R'),'WA')
C('1655','1655-11-22',CA,'170226','B','António Ferreira',('Manuel Rodrigues dos Anjos','Antónia Vieira','B'),'Maria Barreto de Gouveia',('=barreto','B'),'WA')
C('barreto',None,None,None,'-','António Barreto',None,'Domingas Fernandes',None,'G1 WA FU',suf='parent-m1688')
C('1688','1688'""")
r("('António Barreto','Domingas Fernandes','R')","('=barreto','R')")
r("('?','Maria de Gouveia','B'),'G2')","('=1655','B'),'G2 WA')")
r("('Diogo Rodrigues','Isabel [illegible]','B'),'G2')","('=1592','B'),'G2 FL')\nC('1592','1592-11-23',CA,'170468','B','Diogo Rodrigues Camacho',None,'Isabel Afonso',None,'FL')")
r("('António de Azevedo','Margarida Simoa','B'),'Maria Rodrigues',('=1618','B'),'G2 LI')","('António de Azevedo','Margarida Simoa','B'),'Maria Rodrigues',('=1618','B'),'G2 LI FL')")
r("('Gonçalo Pita','Isabel de Carvalho','S'),'Maria Afonso',('Gonçalo Afonso','Maria Gonçalves','B'),'P2')","None,'Maria Afonso',('Gonçalo Afonso','Maria Gonçalves','B'),'P2 PG NP FU')")
i=s.index("\nN('1571h',"); j=s.index('\n',i+1); s=s[:i]+s[j:]
r("# ---- lines\n","""N('1571h','**Rejected parents.** Gonçalo Pita and Isabel de Carvalho appear only in text added later to the 1571 entry. The archive\\'s own note calls the text tampered ("Texto viciado"), and a pencil note on the page says the parents are a later addition. This tree leaves them out.','A real couple with those names married in Funchal in 1551 (558743). Nothing outside the added text ties them to António.')
N('1662rh','The 1662 entry omits "Rocha". His son\\'s marriage in 1690 (170456) and his widow\\'s second marriage in 1675 (170353) show that he is the same man.','His father\\'s name is unreadable. His parents lived in the parish of Madalena.','João Barreto de Amil, who held Manuel de Amil in slavery, was a witness at this marriage.')
N('1662rw','She married Domingos Gomes in 1675 (170353).')
N('1624rh','The 1624 entry calls him Manuel Fernandes. The kinship set out in 170456 gives the name Braga. The last digit of the year is unclear.')
N('1624rwf','His first name is unclear on the scan.')
N('1596hf','The report reads his first name as "Juzarte", with doubt. He was dead by 1596.')
N('1596wf','The record spells him "Furtuzo Enes". He was dead by 1596.')
N('barretoh','António Barreto and Domingas Fernandes lead to Augusta through two children, Inácio and Maria.','One reader of 170445 saw his first name as Fernando rather than António. Three marriages of his other children are reported as naming António.','**Not followed.** A later addition to 170271 names his parents as João Barreto and Isabel de Amil. It is in a different hand, so the reports advise against using it.')
N('1655hf','A Manuel or Melchior Rodrigues dos Anjos is also in this tree, in the 1658 marriage. No report says whether they are the same man.')
N('1592h','His daughter\\'s 1618 marriage calls him Diogo Rodrigues, without "Camacho".')
N('1643lhf','He was dead by the time of this marriage. No marriage of his was found.')
add('1604bwm','Afonso de Azeredo','?','S','')
P['1604bwmf']['src']=['NP']; P['1604bwm']['src']=P['1604bwm']['src']+['NP']
N('1604bwmf','He appears only in a printed genealogy: Clode, *Registo Genealógico de Famílias que Passaram à Madeira*, p. 38. It says that he lived in Canhas about 1540. No record was found that names him.')
# ---- lines
""")
open('gen.py','w').write(s)
