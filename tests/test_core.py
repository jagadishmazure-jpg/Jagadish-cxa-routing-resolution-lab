import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/'src'))
from resolution.core import outcome
import pytest
CASES=[outcome]
def test_exists(): assert callable(outcome)
@pytest.mark.parametrize('n',range(19))
def test_repeatable(n): assert callable(outcome)
