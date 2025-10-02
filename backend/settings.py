import os
from dotenv import load_dotenv

load_dotenv()

PPLX_API_KEY = os.getenv("PPLX_API_KEY", "")
DEMO_MODE = os.getenv("DEMO_MODE", "True").lower() == "true"

# Маппинг ваших пространств: {slug: человеко-читаемое имя}
SPACES = {
    "pitanie-cckQbuMARvueaMnz9yqNXA": "Диетология",
    "klinicheskaia-farmakologiia-xqAz.EcPRVal_a8SA6mzJw": "Клиническая фармакология",
    "terapiia-Cuymvzk9TUuxVyNbl_IeNw": "Терапия",
    "lab-i-dif-diagnostika-wuElmQz2QbyahvMMBpmQ1A": "Лаб. и Диф. диагностика",
    "infektsionnye-zabolevaniia-_4weMYOlQ9SvAEVSf6Hh9g": "Инфекционные заболевания",
    "orit-JCh1vARCT5iUTpe1wJOo_A": "ОРИТ",
    "uzi-Nqq1mAFyT_GuFjrNjdPsnQ": "УЗИ",
    "infuzionnaia-terapiia-ywUdaKT6RPS.Tn0tuq1k6g": "Инфузионная терапия",
}
