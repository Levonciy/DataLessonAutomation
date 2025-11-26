import requests

from project_types import StartInfo

# curl 'https://xn--h1adlhdnlo2c.xn--p1ai/trainer/send-request' \
#   -H 'Accept: application/json, text/javascript, */*; q=0.01' \
#   -H 'Accept-Language: en-US,en;q=0.9,ru;q=0.8' \
#   -H 'Cache-Control: no-cache' \
#   -H 'Connection: keep-alive' \
#   -H 'Content-Type: application/x-www-form-urlencoded; charset=UTF-8' \
#   -H 'DNT: 1' \
#   -H 'Origin: https://xn--h1adlhdnlo2c.xn--p1ai' \
#   -H 'Pragma: no-cache' \
#   -H 'Referer: https://xn--h1adlhdnlo2c.xn--p1ai/lessons/ai-evolution/review?session_id=b148d4e5-bd9c-4698-8034-6d7789c42f6f7b' \
#   -H 'Sec-Fetch-Dest: empty' \
#   -H 'Sec-Fetch-Mode: cors' \
#   -H 'Sec-Fetch-Site: same-origin' \
#   -H 'User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36' \
#   -H 'X-Requested-With: XMLHttpRequest' \
#   -H 'sec-ch-ua: "Not_A Brand";v="99", "Chromium";v="142"' \
#   -H 'sec-ch-ua-mobile: ?0' \
#   -H 'sec-ch-ua-platform: "macOS"' \
#   --data-raw 'type=pupil&id_country=0&id_region=63&id_city=292&class_0=11&school=%D0%93%D0%90%D0%9D%D0%9E%D0%A3+%D0%A1%D0%9E+%22%D0%93%D1%83%D0%B1%D0%B5%D1%80%D0%BD%D0%B0%D1%82%D0%BE%D1%80%D1%81%D0%BA%D0%B8%D0%B9+%D0%BB%D0%B8%D1%86%D0%B5%D0%B9%22&not_from_russia=0&pass_type=self&grade=11&id_trainer=143&id_lesson=82&offline=0&_token=6TD7vKblUwsxVI1jnc1FEMFmGOgpBccplj0vOXtt'

def obtain_session(start: StartInfo) -> str:
    with requests.post(
        "https://xn--h1adlhdnlo2c.xn--p1ai/trainer/send-request",
        cookies=start.cookies,
        headers={
            "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
        },
        data={
            "type": "pupil",
            "id_country": 0,
            "id_region": 63,
            "id_city": 292,
            "class_0": 11,
            "school": "ГАНОУ СО \"Губернаторский лицей\"",
            "not_from_russia": 0,
            "pass_type": "self",
            "grade": 11,
            "id_trainer": 143,
            "id_lesson": 82,
            "offline": 0,
            "_token": start.token
        }
    ) as req:
        return req.json()["url"].split("=")[-1]