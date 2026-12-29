import json,subprocess,urllib.parse,time
B="https://api.zoomcar.com/v8/search?platform=web&device_id=f5036d6a-a8d9-44bc-9336-ccc35d2478aa&device_name=000&version=19.2.0&start_epoch_millis=1798662600000&end_epoch_millis=1798986600000&city=bangalore&type=round_trip&country_code=IND&locale=en&search_session_id=null&lat=12.96095134541796&lng=77.63711984605538&is_microsite_search=false&request_id=cd6522b0-4de1-4559-a2f2-3363d5f107e3"
def get(extra):
    for _ in range(3):
        r=subprocess.run(["curl","-s","-m","40","-A","Mozilla/5.0","-H","Origin: https://www.zoomcar.com","-H","Referer: https://www.zoomcar.com/",B+extra],capture_output=True,text=True)
        try: return json.loads(r.stdout)
        except: time.sleep(2)
d=get(""); cars=d["cars"]; pg=d["pagination"]
while pg.get("has_more"):
    d=get(f"&cache_key={pg['cache_key']}&index={pg['index']}")
    if not d or not d.get("cars"): break
    cars+=d["cars"]; pg=d["pagination"]
json.dump(cars,open("zcars.json","w"))
print(len(cars))
