import pytest
from app.llm_interface import llm_generate_response, parse_symptoms

def test_llm_placeholder():
    """
    [V1 SPEC: EMPTY LLM INTERFACE]
    Placeholder for future LLM tests. 
    Currently asserts None returns since they are stubbed.
    """
    assert llm_generate_response(["Flu"]) is None
    assert parse_symptoms("I have a fever") is None
