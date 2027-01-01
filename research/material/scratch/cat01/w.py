import json,re
o='/Users/carlossalazar/Code/familia-vieira/research/reports/1819/01.md'
D='https://arquivo-abm.madeira.gov.pt/descriptions/'
L=["# 1819 marriage: catalogue survey of death books","",
"Metadata only, from `/api/descriptions` and `/digitalobjects`. No page images were opened.","",
"## Answers",
"- **Canhas 1860-64 is online**, and so is every year from 1860 to 1911 (52 books).",
"- **1837-1859: no Canhas death book is listed.**",
"- **After 1911:** the Ponta do Sol civil death books are online for every year 1911-1925 (the series runs on past 1925). They are *extratos de registo de óbito*, one set for the whole municipality. No other civil death series turned up (`PT/ABM/CRCPTS/003`-`007`, `009`, `010` return nothing).",
"- **Civil books have an alphabetical name index** in the first folios, in all 15 years 1911-1925.",
"- **Grandparents in civil entries: unknown.** The catalogue does not say what an entry names, and no page was read. Do not assume it.",
"- **Parish books: no name index is listed** in any 1860-1911 book's catalogue note. An earlier agent saw no index in the last pages of 1861, 1865, 1870, 1872, 1878, 1881 and 1885. The other years' last pages are unchecked.","",
"## What this means for the search",
"- João Coelho and Ana Pita married in 1819, so the civil books (1911 on) are very unlikely to hold their deaths. Search the parish books.",
"- Already read by margin name, not found: 1865 to 1870 (all of 5992, per `r2-coelho-deaths.md`). Still unread: **1860-64 and 1871-1911**.",
"- Try 1871 onward and 1860-64. The 1865 marriage [166402](%s166402) suggests both were alive in Feb 1865, which puts 1871 onward first. That is not certain, because the entry does not say so outright."%D,
"- The civil index could find their son João (born c.1833) if he died 1911-1925. His entry would likely name parents he shares with all three candidate marriages' names, so it is a poor test.","",
"## Year to book: Canhas parish deaths",
"Images counts every file in the book, covers and blank pages included. Blank folios are as the catalogue gives them.","",
"| Year | Book | Images | Blank folios or written folios | Status |","|---|---|---|---|---|"]
for r in json.load(open('deaths.json')):
    y=int(r['y'])
    m=re.search(r'\((\d+ f\. ms\.)\)',r['Dimensions'] or '')
    n=(r['Note'] or '').replace('\n',' ')
    b=m.group(1)+' written' if m else n.replace('F. em branco: ','blank ').replace('F. com registos não preenchidos: ','unfilled ')
    if 'formulário' in n: b+=', printed forms'
    s='read, not found' if 1865<=y<=1870 else 'unread'
    L.append(f"| {y} | [{r['id']}]({D}{r['id']}) | {r['n']} | {b} | {s} |")
L+=["","## Older parish death books (for the couple's parents and early deaths)","",
"| Years | Book | Online |","|---|---|---|"]
for y,i,on in [('1593-1639',3156,'no'),('1639-1678',41773,'no'),('1679-1720',5094,'yes'),('1720-1749',48628,'yes'),('1749-1771',42580,'yes'),('1771-1783',4350,'yes'),('1783-1814',42393,'yes'),('1814-1819',5092,'yes'),('1819-1825',3831,'yes'),('1825-1836',5242,'yes')]:
    L.append(f"| {y} | [{i}]({D}{i}) | {on} |")
L+=["","## Year to book: Ponta do Sol civil death extracts",
"The index folios come from the catalogue note. Their image files are named `i001.jpg` onward. The 1911 book starts on 1 April; for January to March use the parish book 49186.","",
"| Year | Book | Images | Index folios |","|---|---|---|---|"]
idx={1911:(63335,317,'1-5'),1912:(63289,403,'1-6'),1913:(63290,261,'1-6'),1914:(63291,201,'1-5'),1915:(63292,141,'1-3'),1916:(63293,163,'1-4'),1917:(63294,131,'1-3'),1918:(63295,151,'1-3'),1919:(63296,159,'1-4'),1920:(63297,159,'1-4'),1921:(63298,121,'1-3'),1922:(63299,113,'1-4'),1923:(63300,161,'1-6'),1924:(63301,123,'1-2'),1925:(63302,117,'1-4')}
for y,(i,n,f) in idx.items(): L.append(f"| {y} | [{i}]({D}{i}) | {n} | {f} |")
L+=["","## How to list a book's pages",
"- `GET /api/descriptions/{ID}/digitalobjects` gives each file's `Name` and `DisseminationURL`.",
"- One page: `/api/storage/storageobject?objectId=<DisseminationURL>`.",
"- Parish series: [5121](%s5121), reference `PT/ABM/PPTS01/003`. Civil series: [2710032](%s2710032), reference `PT/ABM/CRCPTS/008`. Fonds: [2654444](%s2654444)."%(D,D,D),
"- Books 1894-1911 name their images `001.jpg` or `000.jpg` onward plus covers, the same pattern as the civil books. None has files named as an index (`i001.jpg`).","",
"## Dead ends",
"- `filter.Parent.Equals` on the search API returns HTTP 400. Use `filter.CompleteUnitId.Like`.",
"- A text search for civil death books by place and year returns mostly Funchal and marriage records. Use the reference `PT/ABM/CRCPTS/008*`.",""]
s='\n'.join(L)
s=s.replace("His entry would likely name parents he shares with all three candidate marriages' names, so it is a poor test.","All three candidate marriages are a João Coelho and, for the chosen one, an Ana Pita; an entry naming only his parents would repeat those names and may not tell the couples apart.")
open(o,'w').write(s)
