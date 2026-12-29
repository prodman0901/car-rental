import json,csv,sys
cars=json.load(open("data/zoomcar_raw_2026-12-29.json"))
CAT={"Swift":"Hatchback","Baleno":"Hatchback","i20":"Hatchback","ALTROZ":"Hatchback","Glanza":"Hatchback","Tiago":"Hatchback",
"Exter":"Crossover","Magnite":"Crossover","Fronx":"Crossover","Sonet":"Crossover","Venue":"Crossover","Brezza":"Crossover","3XO":"Crossover","Nexon":"Crossover","Urban Cruiser":"Crossover","Hyryder":"Crossover","XUV400":"Crossover",
"Creta":"SUV","Seltos":"SUV","Grand Vitara":"SUV","Victoris":"SUV","Thar":"SUV","Harrier":"SUV","XUV700":"SUV","Hector":"SUV","Innova":"MUV (not in scope)","Ertiga":"MUV (not in scope)","XL6":"MUV (not in scope)","Triber":"MUV (not in scope)",
"Dzire":"Sedan (not in scope)","City":"Sedan (not in scope)","Ciaz":"Sedan (not in scope)","Verna":"Sedan (not in scope)","Virtus":"Sedan (not in scope)","e6":"MUV (not in scope)"}
def cat(n):
    for k,v in CAT.items():
        if k.lower() in n.lower(): return v
    return "?"
rows=[]
for c in cars:
    for p in c.get("packages") or []:
        pl=p["price_line_2"]; fb=pl["fare_breakup"]["fare_items"][0]["fare_item"]
        km=next((x["header"] for x in fb if "km" in x["header"].lower() and "extra" not in x["header"].lower()),"Unlimited (no cap shown in listing)")
        ex=next((x["value"] for x in fb if "Extra km" in x["header"]),"n/a (unlimited plan)")
        rows.append(dict(car=c["name"],category=cat(c["name"]),trans=c["accessories"][0],fuel=c["accessories"][1],seats=c["accessories"][2],
          plan=p["label"],price_excl_fees=pl["raw"],km_included=km,extra_km=ex,host=(c.get("host_info") or {}).get("text") or "n/a",car_id=c["car_id"]))
rows.sort(key=lambda r:r["price_excl_fees"])
w=csv.DictWriter(open("data/zoomcar_all_packages.csv","w",newline=""),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
ok=[r for r in rows if r["category"] in("Hatchback","Crossover","SUV") and r["seats"].startswith("5")]
print("in-scope packages",len(ok),"within 12000 excl fees:",[ (r['car'],r['price_excl_fees']) for r in ok if r['price_excl_fees']<=12000])
seen=set();top=[]
for r in ok:
    if len(top)<10 and (r["car_id"],r["plan"]) not in seen: top.append(r); seen.add((r["car_id"],r["plan"]))
for i,r in enumerate(top,1): print(i,r["car"],r["category"],r["trans"],r["plan"].replace("FLEX_DAILY_DRIVE_",""),r["price_excl_fees"],r["km_included"],r["extra_km"])
for cname in("Hatchback","Crossover","SUV"):
    for t in("Manual","Automatic"):
        m=[r for r in ok if r["category"]==cname and r["trans"]==t]
        if m: print("CHEAPEST",cname,t,m[0]["car"],m[0]["price_excl_fees"],m[0]["plan"].replace("FLEX_DAILY_DRIVE_",""),m[0]["km_included"],m[0]["extra_km"])
json.dump(top,open("data/top10.json","w"),indent=1)
