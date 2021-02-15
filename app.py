"""
Flask: GraphQL sistemini çalışmasını sağlayan framework.

Mongoengine: Gerekli MongoDB Bağlantısı sağlayan Bağlantı aracı.

GraphQLAuth: App kurulumunda gerekli header bilgilerinin diğer fonksiyonlar ile bağlantısı sağlayıp
yetkilendirme işleminin gerçekleşmesini sağlayan özel olarak yazılmış middleware.

Schema: GraphQL için gerekli şemanın içe aktarılması.
"""
from flask import Flask
from flask_graphql import GraphQLView
from mongoengine import connect
from middleware.token import (GraphQLAuth)
from schema import schema
import cassiopeia as cass

#MongoDB Bağlantı Url bilgisi
DB_URI = "mongodb+srv://report:report@cluster0.hl5ji.mongodb.net/riottest?retryWrites=true&w=majority"


app = Flask(__name__)
app.debug = True

"""
config işlemi gerekli ayarların flaska aktarılmasını sağlar.

JWT_SECRET_KEY: token değerinde şifrelemek için kullanılan güvenlik anahtarı
JWT_TOKEN_ARGUMENT_NAME: header alanında tokenin hangi argümanda geleceğini belirtir.
JWT_HEADER_TOKEN_PREFIX: tokenden önce gelen prefix
API: Riot Api
"""

app.config["JWT_SECRET_KEY"] = "XBCee262654333--xd"
app.config["JWT_TOKEN_ARGUMENT_NAME"] = "Authorization"
app.config["JWT_HEADER_TOKEN_PREFIX"] = "Bearer"
app.config["API"] = 'RGAPI-0fa59054-724e-463b-b67d-20e9e09b52e2'

auth = GraphQLAuth(app)

"""
Cassiopiea setting
"""
cass.set_riot_api_key("RGAPI-0fa59054-724e-463b-b67d-20e9e09b52e2")
cass.print_calls(False)

connect(host=DB_URI)

app.add_url_rule(
    '/graphql',
    view_func=GraphQLView.as_view('graphql', schema=schema, graphiql=True)
)

if __name__ == '__main__':
    app.run()