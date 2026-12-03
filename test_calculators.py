import subprocess
import sys
from pathlib import Path

import pytest
from advanced_calculator import calculate

@pytest.mark.parametrize('expression, expected', [('2+3*4',14), ('(2+3)*4',20), ('-(2+3)/2',-2.5)])
def test_precedence(expression, expected):
    assert calculate(expression) == expected

@pytest.mark.parametrize('expression', ['', '2..3', '(2+3', '2x3'])
def test_invalid_expression(expression):
    with pytest.raises(ValueError):
        calculate(expression)

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate('2/(3-3)')

@pytest.mark.parametrize('data, expected', [('abc\n','valid number'),('2\n/\n0\n','division by zero'),('2\n+\n3\n','Result: 5.0'),('','Input cancelled')])
def test_basic_cli(data, expected):
    p = subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input=data, capture_output=True, text=True)
    assert p.returncode == 0
    assert expected in p.stdout
    assert 'Traceback' not in p.stderr
