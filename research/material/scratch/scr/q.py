import json,subprocess,sys,urllib.parse as u
def g(p):
    r=subprocess.run(["curl","-s","-m","25","https://arquivo-abm.madeira.gov.pt/api/descriptions/search?"+u.urlencode(p)],capture_output=True,text=True).stdout
    try:return json.loads(r)
    except Exception:return {"Total":"ERR "+r[:100],"Items":[]}
def show(p,n=40):
    d=g(p);print("##",p,d.get("Total"))
    for i in d["Items"][:n]:print(i.get("UnitDateInitial"),i.get("CompleteUnitId"),i["ID"],i.get("UnitTitle"),(i.get("ScopeContent") or "")[:150].replace("\r\n"," "))
if __name__=="__main__":
    for f in ["filter.UnitTitle.ContainsExactPhrase","filter.UnitTitle.Contains","filter.*.ContainsExactPhrase","text","q","filter.UnitTitle"]:
        show({f:"escravo nat. de Angola"},3)
    show({"filter.CompleteUnitId.StartsWith":"PT/ABM/PPTS01/002/00002"},3)
    show({"filter.RootParent":"47511"},3)
