import json,sys,time,urllib.request,urllib.parse
UA="MoneyUnderFireVideoTool/1.0 (educational YouTube explainer)"
for q in sys.argv[1:]:
    print("###",q)
    for attempt in range(4):
        try:
            u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":"filetype:bitmap "+q,"gsrnamespace":6,"gsrlimit":8,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1920})
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=30)); break
        except Exception as e:
            time.sleep(4*(attempt+1)); d={}
    for p in (d.get('query',{}).get('pages',{}) or {}).values():
        ii=p['imageinfo'][0]; m=ii.get('extmetadata',{})
        print(ii['width'],ii['height'],m.get('LicenseShortName',{}).get('value',''),'|',p['title'][5:80],'|',ii.get('thumburl',''))
    time.sleep(3)
