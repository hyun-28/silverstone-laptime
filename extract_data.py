# FastF1로 실버스톤(영국 GP) 레이스 랩 데이터를 뽑아 CSV로 저장하는 스크립트
# (데이터 생성용. 메인 노트북은 이 스크립트를 실행하지 않고 data/ 폴더의 CSV만 읽는다)
#
# 대상: 2021, 2022 영국 그랑프리 (실버스톤) 레이스
#
# Colab 사용법:
#   !pip install -q fastf1
#   !python extract_data.py

import os
import time
import pandas as pd
import fastf1

YEARS = [2021, 2022]
OUT_PATH = "data/silverstone_laps.csv"
CACHE_DIR = "fastf1_cache"

os.makedirs("data", exist_ok=True)
os.makedirs(CACHE_DIR, exist_ok=True)
fastf1.Cache.enable_cache(CACHE_DIR)

all_races = []

for year in YEARS:
    schedule = fastf1.get_event_schedule(year, include_testing=False)
    for i in range(len(schedule)):
        location = schedule["Location"].iloc[i]
        if location != "Silverstone":
            continue
        rnd = int(schedule["RoundNumber"].iloc[i])
        event_name = schedule["EventName"].iloc[i]

        try:
            session = fastf1.get_session(year, rnd, "R")
            session.load(laps=True, telemetry=False, weather=True, messages=False)
            laps = session.laps.reset_index(drop=True)

            df = pd.DataFrame()
            df["Year"] = [year] * len(laps)
            df["Round"] = rnd
            df["EventName"] = event_name
            df["Driver"] = laps["Driver"].values
            df["Team"] = laps["Team"].values
            df["LapNumber"] = laps["LapNumber"].values
            df["TotalLaps"] = laps["LapNumber"].max()
            df["LapTime"] = laps["LapTime"].dt.total_seconds().values
            df["Sector1Time"] = laps["Sector1Time"].dt.total_seconds().values
            df["Sector2Time"] = laps["Sector2Time"].dt.total_seconds().values
            df["Sector3Time"] = laps["Sector3Time"].dt.total_seconds().values
            df["Stint"] = laps["Stint"].values
            df["Compound"] = laps["Compound"].values
            df["TyreLife"] = laps["TyreLife"].values
            df["FreshTyre"] = laps["FreshTyre"].values
            df["Position"] = laps["Position"].values
            df["TrackStatus"] = laps["TrackStatus"].values
            df["PitInLap"] = laps["PitInTime"].notna().values
            df["PitOutLap"] = laps["PitOutTime"].notna().values
            df["IsAccurate"] = laps["IsAccurate"].values
            df["SpeedST"] = laps["SpeedST"].values

            # 랩별 날씨 (실패하면 빈 값으로 둔다)
            try:
                w = laps.get_weather_data().reset_index(drop=True)
                df["AirTemp"] = w["AirTemp"].values
                df["TrackTemp"] = w["TrackTemp"].values
                df["Humidity"] = w["Humidity"].values
                df["Rainfall"] = w["Rainfall"].values
                df["WindSpeed"] = w["WindSpeed"].values
            except Exception as e:
                print("   날씨 데이터 실패:", e)
                for c in ["AirTemp", "TrackTemp", "Humidity", "Rainfall", "WindSpeed"]:
                    df[c] = None

            all_races.append(df)
            print(year, rnd, event_name, "->", len(df), "laps")
        except Exception as e:
            print(year, rnd, event_name, "-> 실패:", e)

        time.sleep(2)

data = pd.concat(all_races, ignore_index=True)
data.to_csv(OUT_PATH, index=False)
print("총 행 수:", len(data))
print("레이스 수:", data.groupby(["Year", "Round"]).ngroups)
print("파일 크기(MB):", round(os.path.getsize(OUT_PATH) / 1024 / 1024, 2))
