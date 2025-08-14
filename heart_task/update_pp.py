#PP UPDATE
import asyncio
import config as CFG
from common import *
import time

async def run(groupid):
    for factionid in CFG.SMTH_FACTIONS:
        await update_personalstats_and_profile(factionid)

async def update_personalstats_and_profile(faction_id):
    modified_time = 1
    file = str(CFG.FACTIONMEMBERS) + str(faction_id) + '.txt'
    if os.path.exists(file):
        modified_time = os.path.getmtime(file)

    current_time = time.time()
    if current_time - modified_time > CFG.CACHETIME:
        processed_data = await getmembers(faction_id)
        if processed_data is None:
            return False
        P(f"update {file} from API")   
        return write_to_file(file, processed_data)
    
async def getmembers(faction_id):
    data = await async_get_from_url(f"https://api.torn.com/faction/{faction_id}?selections=basic&key=" + CFG.APIKEY)
    if "members" not in data:
        return None

    members = {}
    data = data["members"]
    P(f"get {faction_id} data from API...wait")
    for key, value in data.items():
        USER_API_URL = f"https://api.torn.com/user/{key}?selections=personalstats,profile&key=" + CFG.APIKEY
        ret = await async_get_from_url(USER_API_URL)    
        if "personalstats" in ret:
            stats = ret["personalstats"]
            stats["name"] = value["name"]
            stats["position"] = value['position']
            stats["faction_name"] = ret["faction"]["faction_name"]
            stats["level"] = ret["level"]
            stats["age"] = ret["age"]
            stats["hp"] = ret["life"]["maximum"]
            stats["donator"] = ret["donator"]
            stats["property"] = ret["property"]
            if ret.get('competition') is not None and "treats_collected_total" in ret['competition']:
                stats["treats_collected_total"] = ret['competition']['treats_collected_total']
            members[key] = stats
        else:
            print(stats)

        await asyncio.sleep(1)

    P(f"{faction_id} finish.")
    return members