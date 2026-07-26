from __future__ import annotations

from skfd.api_v2 import BuildContextV2

from prelude.metamath_binding import (
    SETMM_IMP_TOKEN,
    SETMM_LPAREN_TOKEN,
    SETMM_NEG_TOKEN,
    SETMM_RPAREN_TOKEN,
    SETMM_WFF_TOKEN,
    SETMM_WI_LABEL,
    SETMM_WN_LABEL,
)

_MODULE_ID = "__prelude__"


def build(ctx: BuildContextV2) -> None:
    mm = ctx.mm

    wff = mm.interner.intern(
        origin_module_id=_MODULE_ID,
        local_name=SETMM_WFF_TOKEN.local_name,
        kind="Const",
        origin_ref=0,
    )
    provable = mm.interner.intern(
        origin_module_id=_MODULE_ID,
        local_name="|-",
        kind="Const",
        origin_ref=0,
    )

    variables = {
        name: mm.interner.intern(
            origin_module_id=_MODULE_ID,
            local_name=name,
            kind="Var",
            origin_ref=0,
        )
        for name in ("ph", "ps", "ch", "th", "ta", "et", "ze", "si", "rh", "mu", "la", "ka")
    }
    ph = variables["ph"]
    ps = variables["ps"]

    floating = tuple(
        mm.f(mm.sym.label(f"w{name}"), tc=wff, var=variable)
        for name, variable in variables.items()
    )

    constants = {
        token.local_name: mm.interner.intern(
            origin_module_id=_MODULE_ID,
            local_name=token.local_name,
            kind="Const",
            origin_ref=0,
        )
        for token in (
            SETMM_LPAREN_TOKEN,
            SETMM_RPAREN_TOKEN,
            SETMM_IMP_TOKEN,
            SETMM_NEG_TOKEN,
        )
    }

    wn_label = mm.sym.label(SETMM_WN_LABEL)
    wi_label = mm.sym.label(SETMM_WI_LABEL)

    mm.a(wn_label, tc=wff, expr=[constants[SETMM_NEG_TOKEN.local_name], ph])
    mm.a(
        wi_label,
        tc=wff,
        expr=[
            constants[SETMM_LPAREN_TOKEN.local_name],
            ph,
            constants[SETMM_IMP_TOKEN.local_name],
            ps,
            constants[SETMM_RPAREN_TOKEN.local_name],
        ],
    )

    mm.export(
        provable,
        wff,
        *variables.values(),
        *floating,
        *constants.values(),
        wn_label,
        wi_label,
    )
