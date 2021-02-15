import graphene


class Mutation(graphene.ObjectType):
    login = graphene.String()

class Person(graphene.ObjectType):
    name = graphene.String()
    age = graphene.Int()

class Query(graphene.ObjectType):
    person = graphene.Field(Person)

schema = graphene.Schema(query=Query, mutation=Mutation)
