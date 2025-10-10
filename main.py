import hevy_api_client as hevy
import httpx
import json
from json_to_tcx import hevy_to_tcx

def Save_Json(data, filename):
    with open (filename, 'w') as f:
        json.dump(data, f, indent=4)
        print("Done saving", filename)

Client = hevy.Client()
Client = hevy.AuthenticatedClient(token="bdacf11b-44f0-4de9-84e1-03efd48bbe6b")

Headers = {
    "accept": "application/json",
    "api-key": "bdacf11b-44f0-4de9-84e1-03efd48bbe6b"
}

response = httpx.get("https://api.hevyapp.com/v1/workouts?page=1&pageSize=5", headers=Headers)

if response.status_code == 200:
    workouts = response.json()

    Save_Json(workouts["workouts"][0], "workouts.json")

    #for workout in workouts.get("items", []):
        #print(workout)

    print(workouts["workouts"][0])
    hevy_to_tcx(workouts["workouts"][0], "workouts.tcx")
    print("TCX file created successfully.")

else:
    print("Error:", response.status_code, response.text)