from flask import _app_ctx_stack as ctx_stack, current_app, request
from functools import wraps
import jwt

from models.user import User as UserModel


def decode_jwt(encoded_token, secret, algorithm):
    """
    Encode edilmiş bir JWT kodunu decode eder.

    :param encoded_token: Decode edilecek encode edilmiş JWT değeri type:String
    :param secret: JWT'yi encode etmek için kullanılan gizli kelime
    :param algorithm: JWT'yi encode etmek için kullanılan algoritma
    :return: JWT den dönen dict içeriği değerler
    """
    # Bu istek ext, iat ve nbf taleplerini doğrulamaktadır.
    data = jwt.decode(encoded_token, secret, algorithms=[algorithm])

    return data


def get_jwt_data(token):
    """
    Encode edilmiş JWT token türünü doğrular ve decode eder.
    :param token: Decode edilecek encode edilmiş JWT token değeri
    :return: JWT token içeriğini dict olarak döndürür.
    """
    jwt_data = decode_jwt(
        encoded_token=token,
        secret=current_app.config["JWT_SECRET_KEY"],
        algorithm="HS256"
    )

    return jwt_data


def verify_jwt_in_argument(token):
    """
    Access token doğrulaması

    :param token: Decode edilecek encode edilmiş JWT token değeri
    :return: JWT token içeriğini dict olarak döndürür.
    """
    jwt_data = get_jwt_data(token)
    ctx_stack.top.jwt = jwt_data



def _extract_header_token_value(request_headers):
    """
    Header Token Control

    Header daki tokeni çıkarır.

    JWT_HEADER_NAME yapılandırmasındaki değişkendeki tokeni kullanır ve
    tokenin önündeki JWT_HEADER_TOKEN_PREFIX değişkeninin belirtilmesi gerekir.

    :param request_headers: Request headers ları dict olarak istiyoruz.
    :return: Token value as a string (None if token is not found)
    """
    authorization_header = request_headers.get(current_app.config["JWT_HEADER_NAME"])
    token_prefix = current_app.config["JWT_HEADER_TOKEN_PREFIX"].lower()
    if authorization_header and authorization_header.lower().startswith(token_prefix):
        return authorization_header.split()[-1]
    return None


def header_jwt_required(fn):
    """
    A decorator to protect a mutation.

    If you decorate a mutation with this, it will ensure that the requester
    has a valid access token before allowing the mutation to be called. This
    does not check the freshness of the access token.
    """

    @wraps(fn)
    def wrapper(cls, *args, **kwargs):
        token = _extract_header_token_value(request.headers)

        try:
            verify_jwt_in_argument(token)
        except:
            raise Exception("TOKEN_BULUNAMADI")

        return fn(cls, *args, **kwargs)

    return wrapper


def header_jwt_role_detect(fn):
    """
    Gerekli role sahip olmayan kullanıcıları engeller.
    """

    @wraps(fn)
    def wrapper(cls, *args, **kwargs):

        user = UserModel.objects.get(email=ctx_stack.top.jwt["email"])

        if user["role"] == "ADMIN":
            return fn(cls, *args, **kwargs)
        else:
            raise Exception("ACCESS_ERROR_USER")

    return wrapper
