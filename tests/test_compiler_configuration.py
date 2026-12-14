import pytest


@pytest.mark.parametrize("adapter, options", [
    ("symft", {"sample_chunk_shots": True}),
    ("symft", {"sample_chunk_shots": -1}),
    ("tsim", {"unsupported_option": True}),
    ("stim", {"trajectory_sharing": True}),
    ("xtim", {"sample_chunk_shots": 0}),
    ("clifft", {"scheduler": {}}),
])
def test_adapter_owns_option_validation(adapter, options):
    from clifft_bench.adapters import load_adapter

    with pytest.raises(ValueError):
        load_adapter(adapter).validate_options(options)
