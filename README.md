# Lab 4 Api Documentation

API доступне за посиланням: https://5i505ubs3b.execute-api.eu-central-1.amazonaws.com/ (але дане посилання без ендпойнту нічого передбаченого кодом не поверне)

Endpoint https://5i505ubs3b.execute-api.eu-central-1.amazonaws.com//hello викликає Lambda-функцію api-handler-lambda, яка повертає JSON-відповідь.

Lambda має політику читання з бакету berezin-lab4-api-test, який створюється разом із файлом data.txt, вміст якого читається при виклику зверненні до ендпойнту.
