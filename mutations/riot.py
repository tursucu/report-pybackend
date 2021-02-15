# flask_graphene_mongo/schema.py
from flask import current_app, request
from datetime import datetime
import graphene
from models.riot import SummonerDataCollection as SummonerData

"""
Token ve Role Kontrolü Yapmamızı sağlamak için.
@header_jwt_required
@header_jwt_role_detect 
"""
from middleware.token import header_jwt_required, header_jwt_role_detect


class SummonerDataCollection(graphene.Mutation):
    class Arguments:
        region = graphene.String()
        tier = graphene.String()
        division = graphene.String()

    status = graphene.Boolean()

    @classmethod
    def mutate(root, _, cls, region, tier, division):
        page = 1
        length = 1

        while 0 < length:
            """
            # Api Bağlantı Call Api sayesinde 10 saniyede tüm işlemlerde yalnızca 500 istek atmaktadır.
            big_data = call_api(region=region, url_module="SummonerDataCollection",
                           url=f'https://{region}.api.riotgames.com/lol/league-exp/v4/entries/RANKED_SOLO_5x5/{tier}/{division}?page={page}&api_key={current_app.config["API"]}')

            # Arttırma İşlemleri
            length = len(big_data)
            page += 1

            # Büyük veriyi döngüye sokar ve kayıt eder. Eğer mevcut ise güncelleme yapar.
            for loop_data in big_data:
                veri = SummonerData.objects(region=region, summonerId=loop_data["summonerId"])
                fields = {
                    "region": region,
                    "summonerId": loop_data["summonerId"]
                }
                veri.update(**fields, upsert=True)
            """
        status = True
        return SummonerDataCollection(status=status)
