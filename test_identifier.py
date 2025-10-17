import pytest
from identifier import Identifier

id_validator = Identifier()

def test_tc1_identificador_valido():
    assert id_validator.validate_identifier("abc123") is True

def test_tc2_comeca_com_digito():
    assert id_validator.validate_identifier("1abc") is False

def test_tc3_caractere_especial():
    assert id_validator.validate_identifier("ab$c") is False

def test_tc4_tamanho_minimo():
    assert id_validator.validate_identifier("a") is True

def test_tc5_tamanho_maximo():
    assert id_validator.validate_identifier("abc123") is True

def test_tc6_mais_de_6_caracteres():
    assert id_validator.validate_identifier("abcdef1") is False

def test_tc7_vazio():
    assert id_validator.validate_identifier("") is False

def test_tc8_apenas_letras():
    assert id_validator.validate_identifier("abcde") is True

def test_tc9_apenas_digitos():
    assert id_validator.validate_identifier("123456") is False
