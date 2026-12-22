import logging
from dataclasses import dataclass
from typing import Dict

from Options import Choice, OptionGroup, OptionSet, PerGameCommonOptions, StartInventoryPool, Toggle
from .locations import DLC_GROUPS, location_table

# Option field for each DLC group in locations.py. `dlc_checks` is the master switch.
DLC_OPTION_FIELDS: Dict[str, str] = {
    "Handsome Jackpot": "handsome_jackpot_checks",
    "Guns, Love, and Tentacles": "guns_love_and_tentacles_checks",
    "Bounty of Blood": "bounty_of_blood_checks",
    "Psycho Krieg": "psycho_krieg_checks",
    "Designer's Cut": "designers_cut_checks",
    "Director's Cut": "directors_cut_checks",
}


class Goal(OptionSet):
    """
    Locations that must all be checked to complete your game.
    Leave empty to use the default goal (Taking Flight).
    """
    display_name = "Goal"
    valid_keys = sorted(location_table.keys())
    default = frozenset()


class KillChecks(Toggle):
    """Add boss, hunt, unique enemy, assassination, bounty and raid kills as checks."""
    display_name = "Kill Checks"
    default = 1


class MissionChecks(Choice):
    """Add missions as checks to the game."""
    display_name = "Mission Checks"
    option_none = 0
    option_main_only = 1
    option_side_only = 2
    option_all = 3
    default = 3


class DLCChecks(Toggle):
    """
    Master switch for all DLC kills and missions. Turn off for a base-game-only
    seed. When on, each DLC follows its own check toggle.
    """
    display_name = "DLC Checks"
    default = 1


class HandsomeJackpotChecks(Toggle):
    """Add Handsome Jackpot kills and missions (DLC 1)."""
    display_name = "Handsome Jackpot Checks"
    default = 1


class GunsLoveAndTentaclesChecks(Toggle):
    """Add Guns, Love, and Tentacles kills and missions (DLC 2)."""
    display_name = "Guns, Love, and Tentacles Checks"
    default = 1


class BountyOfBloodChecks(Toggle):
    """Add Bounty of Blood kills and missions (DLC 3)."""
    display_name = "Bounty of Blood Checks"
    default = 1


class PsychoKriegChecks(Toggle):
    """Add Psycho Krieg kills and missions (DLC 4)."""
    display_name = "Psycho Krieg Checks"
    default = 1


class DesignersCutChecks(Toggle):
    """Add Designer's Cut kills and missions (Arms Race)."""
    display_name = "Designer's Cut Checks"
    default = 1


class DirectorsCutChecks(Toggle):
    """Add Director's Cut kills and missions (Mysteriouslier and Hemovorous)."""
    display_name = "Director's Cut Checks"
    default = 1


class AreaLocks(Toggle):
    """
    Lock every map until its own Access item arrives.
    Covenant Pass and the two event maps are always open. Base game maps connect
    from their story parent, so they open in story order. Each DLC is its own
    branch and has its own check toggle, so DLC maps never block the base game
    and one DLC never blocks another. Maps with no enabled check get no item and
    are never locked by the mod.
    """
    display_name = "Area Locks"
    default = 1


class Gunlocks(Choice):
    """
    Choose how your guns are locked.
    rarity_only: rarities are unlocked as items.
    gun_only: weapon types are unlocked as items.
    both_separately: rarities and weapon types are each their own items.
    both_together: one item per weapon type + rarity combination.
    """
    display_name = "Gun Locks"
    option_none = 0
    option_rarity_only = 1
    option_gun_only = 2
    option_both_separately = 3
    option_both_together = 4
    alias_both_seperately = 3  # old misspelling still accepted in YAMLs
    default = 4


@dataclass
class Borderlands3Options(PerGameCommonOptions):
    goal: Goal
    kill_checks: KillChecks
    mission_checks: MissionChecks
    dlc_checks: DLCChecks
    handsome_jackpot_checks: HandsomeJackpotChecks
    guns_love_and_tentacles_checks: GunsLoveAndTentaclesChecks
    bounty_of_blood_checks: BountyOfBloodChecks
    psycho_krieg_checks: PsychoKriegChecks
    designers_cut_checks: DesignersCutChecks
    directors_cut_checks: DirectorsCutChecks
    gun_locks: Gunlocks
    area_locks: AreaLocks
    start_inventory_from_pool: StartInventoryPool


def _check_dlc_options() -> None:
    """Warn when a DLC group and its check option drift apart."""
    missing = sorted(set(DLC_GROUPS) - set(DLC_OPTION_FIELDS))
    extra = sorted(set(DLC_OPTION_FIELDS) - set(DLC_GROUPS))
    bad_fields = sorted(
        field for field in DLC_OPTION_FIELDS.values()
        if field not in Borderlands3Options.__dataclass_fields__
    )
    if missing or extra or bad_fields:
        logging.warning(
            "Borderlands 3: DLC options do not match the DLC groups "
            f"(no option: {missing}; unknown group: {extra}; no field: {bad_fields})"
        )


_check_dlc_options()


option_groups = [
    OptionGroup("Game Choices", [
        Goal,
    ]),
    OptionGroup("Location Choices", [
        KillChecks,
        MissionChecks,
    ]),
    OptionGroup("DLC Choices", [
        DLCChecks,
        HandsomeJackpotChecks,
        GunsLoveAndTentaclesChecks,
        BountyOfBloodChecks,
        PsychoKriegChecks,
        DesignersCutChecks,
        DirectorsCutChecks,
    ]),
    OptionGroup("Item Choices", [
        Gunlocks,
        AreaLocks,
    ]),
]
