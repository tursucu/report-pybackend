from datetime import datetime
from mongoengine import Document
from mongoengine.fields import (DateTimeField, ReferenceField, StringField, IntField, BooleanField, LongField)


'''
# BigData Model
'''


class SummonerDataCollection(Document):
    meta = {'collection': 'SummonerDataCollection', 'strict': False}
    region = StringField()
    summonerId = StringField()


'''
# Summoner Model
'''


class Summoner(Document):
    meta = {'collection': 'summoner', 'strict': False}
    region = StringField()
    summonerId = StringField()
    accountId = StringField()
    puuid = StringField()
    summonerName = StringField()
    profileIconId = IntField()
    revisionDate = LongField()
    summonerLevel = LongField()
    lastUpdate = LongField()


'''
    # League MongoDB Model
'''


class League(Document):
    meta = {'collection': 'league', 'strict': False}
    region = StringField()
    leagueId = StringField()
    queueType = StringField()
    tier = StringField()
    rank = StringField()
    summonerId = StringField()
    summonerName = StringField()
    leaguePoints = IntField()
    losses = IntField()
    wins = IntField()
    veteran = BooleanField()
    inactive = BooleanField()
    freshBlood = BooleanField()
    hotStreak = BooleanField()
    test = ReferenceField(Ref)


class MiniSeries(Document):
    meta = {'collection': 'miniseries', 'strict': False}
    region = StringField()
    queueType = StringField()
    summonerId = StringField()
    progress = StringField()
    target = IntField()
    losses = IntField()
    wins = IntField()
