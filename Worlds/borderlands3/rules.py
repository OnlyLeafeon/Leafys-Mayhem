from typing import TYPE_CHECKING

from worlds.generic.Rules import add_rule

from .locations import (AREA_PARENTS, UNLOCKED_AREAS, area_item_name,
                        areas_with_checks, location_table)
from .regions import area_entrance_name, dlc_containers, nearest_parent

if TYPE_CHECKING:
    from . import Borderlands3World

#Children of the vault
def can_complete_main_1(state, player, world) -> bool:
    return True

#From the ground up
def can_complete_main_2(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("The Droughts Access", player))
        and can_complete_main_1(state, player, world)
    )

#Cult Following
def can_complete_main_3(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Ascension Bluff Access", player))
        and can_complete_main_2(state, player, world)
    )

#Taking Flight
def can_complete_main_4(state, player, world) -> bool:
    return (can_complete_main_3(state, player, world))

#Sanctuary
def can_complete_main_5(state, player, world) -> bool:
    return (can_complete_main_4(state, player, world))

#hostile takeover
def can_complete_main_6(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Meridian Outskirts Access", player) 
        and state.has("Meridian Metroplex Access", player))
        and can_complete_main_5(state, player, world)  
    )

#impending storm
def can_complete_main_7(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Athenas Access", player))
        and can_complete_main_6(state, player, world)
    )

#space laser tag
def can_complete_main_8(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Skywell-27 Access", player))
        and can_complete_main_7(state, player, world)
    )

#atlas
def can_complete_main_9(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Atlas HQ Access", player))
        and can_complete_main_8(state, player, world)
    )

#beneath the meridain
def can_complete_main_10(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Neon Atrerial Access", player) 
        and state.has("The Forgotten Basilica Access", player))
        and can_complete_main_9(state, player, world)  
    )

#hammerlocked
def can_complete_main_11(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Floodmore Basin Access", player) 
        and state.has("The Anvil Access", player))
        and can_complete_main_10(state, player, world)  
    )

#harpy lair
def can_complete_main_12(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Jakobs Estate Access", player))
        and can_complete_main_11(state, player, world)
    )

#guns of reliance
def can_complete_main_13(state, player, world) -> bool:
    return (can_complete_main_12(state, player, world))

#Family jewel
def can_complete_main_14(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Voracious Canopy Access", player))
        and can_complete_main_13(state, player, world)
    )

#rogue
def can_complete_main_15(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Abermire Access", player))
        and can_complete_main_14(state, player, world)
    )

#cold grave
def can_complete_main_16(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Blackbarrel Cellars Access", player) 
        and state.has("The Floating Tomb Access", player))
        and can_complete_main_15(state, player, world)  
    )

#Blood drive
def can_complete_main_17(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Devils Razor Access", player) 
        and state.has("The Splinterlands Access", player) and state.has("Carnivora Access", player)
        and state.has("Guts of Carnivora Access", player))
        and can_complete_main_16(state, player, world)  
    )

#angels speed
def can_complete_main_18(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Konrad's Hold Access", player)
        and state.has("Sandblast Scar Access", player))
        and can_complete_main_17(state, player, world)
    )

#vault
def can_complete_main_19(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Cathedral of the Twin Gods Access", player)
         and state.has("The Great Vault Access", player))
        and can_complete_main_18(state, player, world)
    )

#First
def can_complete_main_20(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Desolation's Edge Access", player))
        and can_complete_main_19(state, player, world)
    )

#Giants
def can_complete_main_21(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Tanzendeer Ruins Access", player))
        and can_complete_main_20(state, player, world)
    )

#Starlight
def can_complete_main_22(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("The Pyre of Stars Access", player))
        and can_complete_main_21(state, player, world)
    )

#End of game
def can_complete_main_23(state, player, world) -> bool:
    return (
        (not world.options.area_locks.value or state.has("Destroyer's Rift Access", player))
        and can_complete_main_22(state, player, world)
    )

#moxxi dlc
def can_complete_dlc1main_1(state, player, world) -> bool:
    return (
        can_complete_main_4(state, player, world)
    )


def set_rules(world: "Borderlands3World") -> None:
    player = world.player
    multiworld = world.multiworld

    if world.options.area_locks.value:
        containers = dlc_containers(world)

        for area in areas_with_checks(world):
            if area in UNLOCKED_AREAS:
                continue

            parent = nearest_parent(
                world,
                AREA_PARENTS.get(area),
                containers
            )

            entrance_name = area_entrance_name(area, parent)
            entrance = multiworld.get_entrance(
                entrance_name,
                player
            )

            item_name = area_item_name(area)

            add_rule(
                entrance,
                lambda state, item=item_name:
                    state.has(item, player)
            )

    main_missions = [
        ("Children of the Vault", can_complete_main_1),
        ("From the Ground Up", can_complete_main_2),
        ("Cult Following", can_complete_main_3),
        ("Taking Flight", can_complete_main_4),
        ("Sanctuary", can_complete_main_5),
        ("Hostile Takeover", can_complete_main_6),
        ("The Impending Storm", can_complete_main_7),
        ("Space-Laser Tag", can_complete_main_8),
        ("Atlas, At Last", can_complete_main_9),
        ("Beneath the Meridian", can_complete_main_10),
        ("Hammerlocked", can_complete_main_11),
        ("Lair of the Harpy", can_complete_main_12),
        ("The Guns of Reliance", can_complete_main_13),
        ("The Family Jewel", can_complete_main_14),
        ("Going Rogue", can_complete_main_15),
        ("Cold as the Grave", can_complete_main_16),
        ("Blood Drive", can_complete_main_17),
        ("Angels and Speed Demons", can_complete_main_18),
        ("The Great Vault", can_complete_main_19),
        ("The First Vault Hunter", can_complete_main_20),
        ("Footsteps of Giants", can_complete_main_21),
        ("In the Shadow of Starlight", can_complete_main_22),
        ("Divine Retribution", can_complete_main_23),
    ]

    for mission, rule in main_missions:
        if mission not in location_table:
            continue

        try:
            location = multiworld.get_location(mission, player)
        except KeyError:
            continue

        add_rule(
            location,
            lambda state, rule=rule:
                rule(state, player, world)
        )
