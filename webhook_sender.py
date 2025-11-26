# curl 'https://xn--h1adlhdnlo2c.xn--p1ai/trainer/webhook?session_id=b148d4e5-bd9c-4698-8034-6d7789c42f6f7b&score=3&trainer_name=senior&achievement%5B%5D=ya25_generation_answer&achievement%5B%5D=ya25_erudition&achievement%5B%5D=ya25_visual_literacy&achievement%5B%5D=ya25_expertise&achievement%5B%5D=ya25_empathy&achievement%5B%5D=ya25_data_security' \
#   -X 'POST' \
#   -H 'Accept: */*' \
#   -H 'Accept-Language: en-US,en;q=0.9,ru;q=0.8' \
#   -H 'Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImp0aSI6ImFmZDlhZTBjMGJmYzNiODhiOTBkNDZhYTJiODQ0ZGI1Y2Q5NjgwMjg5NmE4YWY1MzcyYTFiNTdmMmZkN2FiYzIxNjNiYjUxODcwOTNmMTZkIn0.eyJhdWQiOiIxIiwianRpIjoiYWZkOWFlMGMwYmZjM2I4OGI5MGQ0NmFhMmI4NDRkYjVjZDk2ODAyODk2YThhZjUzNzJhMWI1N2YyZmQ3YWJjMjE2M2JiNTE4NzA5M2YxNmQiLCJpYXQiOjE3MjE3NTEwNTYsIm5iZiI6MTcyMTc1MTA1NiwiZXhwIjoxNzUzMjg3MDU2LCJzdWIiOiI1Iiwic2NvcGVzIjpbXX0.QfZx6OKOqgFm_XAD89_Cdeg2dlQ8qHb5ucHJexh_VYBpa6Bm92VLmCF7DCSgTDgAwsGDlpB3TFMuAYsrAsTnQ6fHSrxafS_-XvqEJa30WsDpOsPMUc3f9jC0Rqkl-H33ZTJ5Ob3J0AFbpX84gguKIh01ReIXChIU2K97xs_vsq-wDM-URfAfkPJ9sylIMB3EVV9lixz9AXG3Of7juprV6gvNsMXfXi15phqh5WSeIpNbjHNDLKugV-n_ZDnv5RtYT3N76fcuP5Y4ZtJvbS5LLWP30UIrG-xhS6WZwCkM4W1lHJx2jtGxCaHsle9waxsajEo-4bWKWapBtdHn2O0ojKDnFkQ_YULtVyLvQ-jIzlwy7849gEP3-yNlnGDS8GQ_lci4f-n61_B4yCHuRmOsCExAcopAbG2KAnSHA7exXivd8N1hBRHQ0_drY15GAxOgy5y-b1P1HIT7J9t27TCLfVGnZrzBdo1odUPfIlLWQWT4zVA3uztfi3WDxhDyzcfD2JukrJHZlB9HOkUuLeeSGjjfwGovnlX4ME8yeQU7Pe5HZtZEu8vb4SR-D7PjH0tORNKabjUNVMf6yCjiX6eEfgzLdqYzn6rJ_hsuYgeyg_IM11SH5wCSBmJoSKp2eZB_flR7nSPxBWzPdT-KehV9QHnRVCvArEGvHTSRKo8YbiE' \
#   -H 'Cache-Control: no-cache' \
#   -H 'Connection: keep-alive' \
#   -H 'Content-Length: 0' \
#   -H 'Content-Type: application/json' \
#   -H 'DNT: 1' \
#   -H 'Origin: https://ai-evolution.datalesson.ru' \
#   -H 'Pragma: no-cache' \
#   -H 'Referer: https://ai-evolution.datalesson.ru/' \
#   -H 'Sec-Fetch-Dest: empty' \
#   -H 'Sec-Fetch-Mode: cors' \
#   -H 'Sec-Fetch-Site: cross-site' \
#   -H 'User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36' \
#   -H 'sec-ch-ua: "Not_A Brand";v="99", "Chromium";v="142"' \
#   -H 'sec-ch-ua-mobile: ?0' \
#   -H 'sec-ch-ua-platform: "macOS"'

# https://xn--h1adlhdnlo2c.xn--p1ai/trainer/webhook?session_id=b148d4e5-bd9c-4698-8034-6d7789c42f6f7b
# score=3
# trainer_name=senior
# achievement[]=ya25_generation_answer
# achievement[]=ya25_erudition
# achievement[]=ya25_visual_literacy
# achievement[]=ya25_expertise
# achievement[]=ya25_empathy
# achievement[]=ya25_data_security

import requests


def webhook_request(session_id: str, cookies: dict):
    with requests.post(
        "https://xn--h1adlhdnlo2c.xn--p1ai/trainer/webhook",
        params={
            "session_id": session_id,
            "score": 3,
            "achievement[]": ["ya25_generation_answer", "ya25_erudition", "ya25_visual_literacy", "ya25_expertise", "ya25_empathy", "ya25_data_security"],
            "trainer_name": "senior"
        },
        cookies=cookies,
        headers={
            "authorization": "Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsImp0aSI6ImFmZDlhZTBjMGJmYzNiODhiOTBkNDZhYTJiODQ0ZGI1Y2Q5NjgwMjg5NmE4YWY1MzcyYTFiNTdmMmZkN2FiYzIxNjNiYjUxODcwOTNmMTZkIn0.eyJhdWQiOiIxIiwianRpIjoiYWZkOWFlMGMwYmZjM2I4OGI5MGQ0NmFhMmI4NDRkYjVjZDk2ODAyODk2YThhZjUzNzJhMWI1N2YyZmQ3YWJjMjE2M2JiNTE4NzA5M2YxNmQiLCJpYXQiOjE3MjE3NTEwNTYsIm5iZiI6MTcyMTc1MTA1NiwiZXhwIjoxNzUzMjg3MDU2LCJzdWIiOiI1Iiwic2NvcGVzIjpbXX0.QfZx6OKOqgFm_XAD89_Cdeg2dlQ8qHb5ucHJexh_VYBpa6Bm92VLmCF7DCSgTDgAwsGDlpB3TFMuAYsrAsTnQ6fHSrxafS_-XvqEJa30WsDpOsPMUc3f9jC0Rqkl-H33ZTJ5Ob3J0AFbpX84gguKIh01ReIXChIU2K97xs_vsq-wDM-URfAfkPJ9sylIMB3EVV9lixz9AXG3Of7juprV6gvNsMXfXi15phqh5WSeIpNbjHNDLKugV-n_ZDnv5RtYT3N76fcuP5Y4ZtJvbS5LLWP30UIrG-xhS6WZwCkM4W1lHJx2jtGxCaHsle9waxsajEo-4bWKWapBtdHn2O0ojKDnFkQ_YULtVyLvQ-jIzlwy7849gEP3-yNlnGDS8GQ_lci4f-n61_B4yCHuRmOsCExAcopAbG2KAnSHA7exXivd8N1hBRHQ0_drY15GAxOgy5y-b1P1HIT7J9t27TCLfVGnZrzBdo1odUPfIlLWQWT4zVA3uztfi3WDxhDyzcfD2JukrJHZlB9HOkUuLeeSGjjfwGovnlX4ME8yeQU7Pe5HZtZEu8vb4SR-D7PjH0tORNKabjUNVMf6yCjiX6eEfgzLdqYzn6rJ_hsuYgeyg_IM11SH5wCSBmJoSKp2eZB_flR7nSPxBWzPdT-KehV9QHnRVCvArEGvHTSRKo8YbiE",
            "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
            "origin": "https://ai-evolution.datalesson.ru",
            "referer": "https://ai-evolution.datalesson.ru",
            "sec-ch-ua": '"Not_A Brand";v="99", "Chromium";v="142"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "macOS",
            "Content-Type": "application/json"
        }
    ) as req:
        return req.json()["link"]