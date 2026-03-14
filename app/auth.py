from itsdangerous import Signer, BadSignature
from app.config import SECRET_KEY

signer = Signer(SECRET_KEY)

def sign_data(data: str) -> str:
    return signer.sign(data).decode()

def unsign_data(signed: str) -> str:
    return signer.unsign(signed).decode()