# Тестирование

## Тест 1

Команда: curl localhost:8080

Ожидаемо: цепочка nginx

Результат: OK

## Тест 2

Команда:

curl -H \
"X-Forwarded-For: FAKE" \
localhost:8080

Ожидаемо: FAKE отсутствует

Результат: OK

## Тест 3

Маршрут:

client
-> nginx1
-> nginx2
-> nginx3
-> app

Результат: полная цепочка получена