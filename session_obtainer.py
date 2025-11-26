import requests
from project_types import StartInfo

def obtain_session(start: StartInfo) -> str:
    """Получение id сессии

    Args:
        start (StartInfo): информация, полученная из первого реквеста

    Returns:
        str: id сессии
    """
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