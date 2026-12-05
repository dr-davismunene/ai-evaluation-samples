import json
import math
from pathlib import Path

import pytest

from evalsamples import reference

ROOT = Path(__file__).resolve().parents[1] / "problems"
FUNCS = {'01-incline-friction': ('incline_with_friction', 0), '02-infinite-well-uncertainty': ('infinite_well_position_spread', None), '03-two-level-heat-capacity': ('schottky_peak', 0), '04-field-inside-charged-sphere': ('field_inside_charged_sphere', None), '05-thin-film-interference': ('thin_film_min_thickness', None), '06-adiabatic-expansion-work': ('adiabatic_expansion_work', 1), '07-critically-damped-oscillator': ('critically_damped', None), '08-bayes-diagnostic-test': ('bayes_positive_predictive', None), '09-rc-lowpass-filter': ('rc_lowpass', 1), '10-cantilever-deflection': ('cantilever_tip_deflection', None)}


def load(slug):
    return json.loads((ROOT / slug / "answer.json").read_text())


def computed(slug):
    name, index = FUNCS[slug]
    value = getattr(reference, name)()
    if index is not None:
        value = value[index]
    a = load(slug)
    if "mm" in a["quantity"]:
        value *= 1e3
    if "nm" in a["quantity"]:
        value *= 1e9
    return value


@pytest.mark.parametrize("slug", sorted(FUNCS))
def test_reference_answer_matches_computation(slug):
    a = load(slug)
    assert math.isclose(computed(slug), a["reference"], rel_tol=a["rel_tol"])


@pytest.mark.parametrize("slug", sorted(FUNCS))
def test_flawed_answer_is_outside_tolerance(slug):
    a = load(slug)
    assert not math.isclose(a["flawed"], a["reference"], rel_tol=10 * a["rel_tol"])


def test_physical_limits():
    a, _, _ = reference.incline_with_friction(mu_k=0.0)
    assert math.isclose(a, reference.G * 0.5, rel_tol=1e-12)
    assert reference.infinite_well_position_spread(n=200) == pytest.approx(1 / math.sqrt(12), rel=1e-4)
    assert reference.field_inside_charged_sphere(r=0.1 - 1e-12) == pytest.approx(
        reference.field_inside_charged_sphere(r=0.1 + 1e-12), rel=1e-6
    )
    x = reference.critically_damped(t=0.0)
    assert x == 1.0
    _, mag, _ = reference.rc_lowpass(f=reference.rc_lowpass()[0])
    assert mag == pytest.approx(1 / math.sqrt(2))
