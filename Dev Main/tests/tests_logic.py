from unittest.mock import patch
from logic import play

# method: mocking 

def test_logic_by_mocking():

    with patch("",return_value=6) 

    result = run() #This run is the function in Logic that runs it

    assert result == "Nice"