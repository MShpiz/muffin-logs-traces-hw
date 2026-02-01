# Отчет

## Какие манифесты были сделаны
1. доработан docker-compose.yml, теперь там есть контейнеры Loki, Zipkin, Grafana
2. доработан deployment.yaml  muffin-wallet, добавлен сайдкар с promtail
3. добавлен config map для promtail

## Разворачивание приложения
1.
```
cd ./manifests
docker compose -f  ./docker-compose-prometheus.yml -f ./docker-compose.yaml up -d
helmfile apply
```
2. ждем пока поднимутся поды (около 2х минут)


## Запускаем скрипт с запросами
```
python muffin-requests.py
```


## Просмотр метрик в графане
json файлы для dashboard лежат в папке json dashboards

Логи
![./logs.png](./logs.png)

Трейсы
![./trace.png](./trace.png)

