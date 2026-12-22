"""DLC check settings for this slot, sent by the Borderlands 3 apworld.

The world sends the DLC options in slot_data["options"]:
    dlc_checks (master switch) and one toggle per DLC:
    handsome_jackpot_checks, guns_love_and_tentacles_checks,
    bounty_of_blood_checks, psycho_krieg_checks, designers_cut_checks,
    directors_cut_checks.
It also sends the result per DLC group in slot_data["dlc_options"]:
    {"Handsome Jackpot": True/False, ...}
Older worlds send only options.dlc_checks, one switch for all DLCs.
"""

from __future__ import annotations

from mods_base import command

from .utils import log

# DLC group name in the apworld -> option name in options.py and in the YAML.
DLC_FIELDS = {
    "Handsome Jackpot": "handsome_jackpot_checks",
    "Guns, Love, and Tentacles": "guns_love_and_tentacles_checks",
    "Bounty of Blood": "bounty_of_blood_checks",
    "Psycho Krieg": "psycho_krieg_checks",
    "Designer's Cut": "designers_cut_checks",
    "Director's Cut": "directors_cut_checks",
}

_dlc_enabled: dict[str, bool] = {}
_dlc_known = False


def reset_dlc_settings() -> None:
    """Forget the DLC settings before a new connection."""
    global _dlc_known
    _dlc_enabled.clear()
    _dlc_known = False


def _as_bool(value: object) -> bool:
    if isinstance(value, str):
        return value.strip().lower() not in ("", "0", "false", "no", "off")
    return bool(value)


def apply_dlc_slot_data(slot_data: dict | None) -> None:
    """Read the DLC check settings from slot_data."""
    global _dlc_known
    reset_dlc_settings()
    data = slot_data or {}
    options = data.get("options")
    if not isinstance(options, dict):
        options = {}
    master = options.get("dlc_checks")
    master_on = _as_bool(master) if master is not None else True
    dlc_options = data.get("dlc_options")

    if isinstance(dlc_options, dict) and dlc_options:
        for group, field in DLC_FIELDS.items():
            if group in dlc_options:
                _dlc_enabled[group] = master_on and _as_bool(dlc_options[group])
            else:
                _dlc_enabled[group] = master_on and _as_bool(options.get(field, 1))
        _dlc_known = True
    elif master is not None or any(field in options for field in DLC_FIELDS.values()):
        for group, field in DLC_FIELDS.items():
            _dlc_enabled[group] = master_on and _as_bool(options.get(field, 1))
        _dlc_known = True

    if not _dlc_known:
        log("<dlc> no DLC settings in slot data")
        return
    log(f"<dlc> check settings: {dlc_summary()}")


def dlc_settings_known() -> bool:
    return _dlc_known


def dlc_groups() -> dict[str, bool]:
    """DLC group name -> checks on/off for this slot."""
    return dict(_dlc_enabled)


def dlc_group_enabled(group: str) -> bool:
    """True when a DLC group's checks are on. Unknown groups count as on."""
    return _dlc_enabled.get(str(group), True)


def dlc_summary() -> str:
    if not _dlc_enabled:
        return "none"
    return ", ".join(
        f"{group}: {'on' if enabled else 'off'}"
        for group, enabled in _dlc_enabled.items()
    )


@command(description="Show the DLC check settings for this slot")
def ap_dlc(args) -> None:  # noqa: ARG001 - required by command signature
    if not _dlc_known:
        log("<dlc> no DLC settings yet - connect to a server first")
        return
    log(f"<dlc> check settings: {dlc_summary()}")
