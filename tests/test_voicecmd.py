import pytest
import ai.voicecmd as mod

CASES = [
    ("vcm_slot_fill", (1,)),
    ("vcm_correction_override", (1,)),
    ("vcm_multi_slot", (1,)),
    ("vcm_undo_single", (1,)),
    ("vcm_clarify_lowconf", (1,)),
    ("vcm_intent_validate", (1,)),
    ("load_voicecmd", (1,)),
    ("build_voicecmd", (1,)),
    ("render_voicecmd", (1,)),
    ("validate_voicecmd", (1,)),
    ("metrics_voicecmd", (1,)),
    ("audit_voicecmd", (1,)),
    ("fallback_voicecmd", (1,)),
    ("determinism_voicecmd", (1,)),
    ("replay_voicecmd", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
