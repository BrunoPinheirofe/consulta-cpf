import re
from datetime import datetime 
def valida_cpf(cpf):
    cpf = cpf.replace('.', '').replace('-', '')
    if len(cpf) != 11 or not cpf.isdigit():
        return False
    match_re = re.match(r'(\d)\1{10}', cpf)
    if match_re:
        return False

    # Calcula o primeiro dígito
    nove_primeiros_digitos = cpf[:9]
    soma_dos_digitos = sum(int(digito) * (10 - i) for i, digito in enumerate(nove_primeiros_digitos))
    resto_divisao = soma_dos_digitos % 11
    if resto_divisao < 2:
        primeiro_digito = '0'
    else:
        primeiro_digito = str(11 - resto_divisao)

    # Calcula o segundo dígito
    dez_primeiros_digitos = nove_primeiros_digitos + primeiro_digito
    soma_dos_digitos = sum(int(digito) * (11 - i) for i, digito in enumerate(dez_primeiros_digitos))
    resto_divisao = soma_dos_digitos % 11
    if resto_divisao < 2:
        segundo_digito = '0'
    else:
        segundo_digito = str(11 - resto_divisao)

    cpf_valido = cpf == nove_primeiros_digitos + primeiro_digito + segundo_digito
    return cpf_valido

def valida_data(data):
    try:
        datetime.strptime(data, "%d/%m/%Y")
        return True
    except ValueError:
        return False