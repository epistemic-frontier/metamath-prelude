from skfd.authoring.ids import OwnerId
from skfd.authoring.metamath_language import LiteralAtom, VariableAtom
from skfd.authoring.term import VariableRef

import prelude


def test_public_api_is_semantic_only() -> None:
    assert prelude.__all__ == [
        "IMP",
        "LANGUAGE",
        "NOT",
        "PRELUDE_UNICODE_NOTATION",
        "SETMM_PRELUDE_BINDING",
        "WFF",
        "WFF_VARIABLE",
        "Imp",
        "Not",
    ]

    for legacy_name in (
        "Builtins",
        "HILBERT_DEBUG_CATALOG",
        "HILBERT_DEBUG_RULES",
        "make_hilbert_rules",
        "wff_atom",
        "wn",
        "imp",
    ):
        assert not hasattr(prelude, legacy_name)


def test_semantic_language_notation_and_binding_round_trip() -> None:
    phi_ref = VariableRef("schema", OwnerId("test"), "phi", prelude.WFF_VARIABLE)
    psi_ref = VariableRef("schema", OwnerId("test"), "psi", prelude.WFF_VARIABLE)
    phi = prelude.LANGUAGE.variable(phi_ref)
    psi = prelude.LANGUAGE.variable(psi_ref)

    formula = prelude.Imp(prelude.Not(phi), psi)
    assert formula.constructor == prelude.IMP
    assert formula.arguments[0].constructor == prelude.NOT
    assert prelude.PRELUDE_UNICODE_NOTATION.parse(
        "-. phi -> psi",
        {"phi": phi_ref, "psi": psi_ref},
    ) == formula

    atoms = prelude.SETMM_PRELUDE_BINDING.lower(formula)
    assert [
        atom.token.local_name
        if isinstance(atom, LiteralAtom)
        else atom.variable.local_key
        for atom in atoms
    ] == ["(", "-.", "phi", "->", "psi", ")"]
    assert sum(isinstance(atom, VariableAtom) for atom in atoms) == 2
