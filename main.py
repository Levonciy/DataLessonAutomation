from first_task_marker import mark_first_task
from session_info_obtainer import obtain_session_info
from session_obtainer import obtain_session
from start_info_obtainer import obtain_token
from webhook_sender import webhook_request

print("Получаем стартовый токен...")
start = obtain_token()
print("Стартовый токен:", start)

print("Получаем сессию...")
session_id = obtain_session(start)
print("Сессия:", session_id)

print("Получаем информацию о сессии...")
session_info = obtain_session_info(session_id, start.cookies)
print(session_info.model_dump_json(indent=4))

print("Отмечаем выполнение первого задания...")
mark_first_task(session_id)

print("Отмечаем выполнение работы...")
print("Ссылка на сертификат:", webhook_request(session_id, start.cookies))