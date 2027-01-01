from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for w,h,n in ((1400,900,'d'),(390,844,'m')):
        g=b.new_page(viewport={'width':w,'height':h}); e=[]; g.on('pageerror',lambda x:e.append(str(x)))
        g.goto('http://127.0.0.1:8877/tree.html'); g.wait_for_timeout(800); g.screenshot(path=n+'0.png')
        for q in ('Amil','Gaspar Afonso','Lisbon','Venezuela','drown','slave'):
            g.fill('#q',q); g.wait_for_timeout(200); print(n,q,'->',g.inner_text('#hits')[:200].replace('\n',' | '))
        g.fill('#q','Manuel de Amil'); g.keyboard.press('Enter'); g.wait_for_timeout(800)
        print(g.inner_text('#panel')[:1500]); g.screenshot(path=n+'1.png')
        for i in ('maria-mother-of-manuel-de-amil','antonia-pita-1903'):
            g.goto('http://127.0.0.1:8877/tree.html#'+i); g.reload(); g.wait_for_timeout(600); print('##',i,g.inner_text('#panel')[:900])
        print(e)
