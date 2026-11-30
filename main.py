from dis import Instruction

from AoE2ScenarioParser.datasets.effects import attributes
from AoE2ScenarioParser.objects.support import area


from logging import disable
from AoE2ScenarioParser.datasets.trigger_lists import *
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
from pyexpat.errors import messages

# Information of unit/building/hero and tech IDs
from AoE2ScenarioParser.datasets.projectiles import ProjectileInfo
from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge
from AoE2ScenarioParser.datasets.object_support import *
from AoE2ScenarioParser.datasets.other import OtherInfo
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.datasets.heroes import HeroInfo
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.techs import TechInfo
# Information about player IDs
from AoE2ScenarioParser.datasets.players import PlayerId, PlayerColorId, ColorId
from manutention_file import  main
from AoE2ScenarioParser import scenarios
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
# Information about terrain IDs
from AoE2ScenarioParser.datasets.terrains import TerrainId
from Ai_kicker import ai_kick
from dialogue_and_event import start_of_the_game, middle_area, jungle_fortress, last_area, the_first_fortress, the_blackmist
from AoE2ScenarioParser.datasets.trigger_lists import \
    DiplomacyState, Operation, ButtonLocation, PanelLocation, \
    TimeUnit, VisibilityState, DifficultyLevel, TechnologyState, \
    Comparison, ObjectAttribute, Attribute, UnitAIAction, \
    AttackStance, ObjectType, ObjectClass, DamageClass, \
    HeroStatusFlag, Hotkey, BlastLevel, TerrainRestrictions, \
    ColorMood, ObjectState, SecondaryGameMode, ChargeType, \
    ChargeEvent, CombatAbility, FogVisibility, GarrisonType, \
    OcclusionMode, ProjectileHitMode, ProjectileVanishMode, \
    UnitTrait, ProjectileSmartMode, Age, ActionType, VictoryTimerType
from link_file import All_scenario_link
from AoE2ScenarioParser.objects.data_objects.trigger import Trigger
from AoE2ScenarioParser.objects.data_objects.unit import Unit
from AoE2ScenarioParser.objects.support import area
from AoE2ScenarioParser.objects.managers.unit_manager import UnitManager
from AoE2ScenarioParser.objects.managers.trigger_manager import TriggerManager
from AoE2ScenarioParser.objects.managers.map_manager import MapManager
from AoE2ScenarioParser.objects.managers.player_manager import PlayerManager
from AoE2ScenarioParser.objects.managers.message_manager import MessageManager

from AoE2ScenarioParser.objects.support.area import Area
from AoE2ScenarioParser.scenarios.support.data_triggers import DataTriggers

from AoE2ScenarioParser.objects.managers.option_manager import OptionManager

from AoE2ScenarioParser.datasets.support.info_dataset_base import InfoDatasetBase
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
from XS import xs_function,danger_level, wave_function, danger_rule_spawn, Gary_buerg_xs, Markus_skioliose_XS, Morange_legellan_xs,hamish_davelton_xs, warmer_stephano_xs, harris_galvas_xs, area_open, xs_old_man_relic, xs_forge, xs_function_creator, wave_activation, danger_upgrade, orange_unit_xs,XP_BONUS_RULE
from level_display import level_display
from wave_composition import spawn_data_wave
from Class_function import John_Galverb, Gary_buerg,Markus_skoliose, Morange_legellan, Hamish_davelton, Warmer_stephano, Haris_galvas, handbook
from special_area import special_area_function
from Barrack_defense import barrack_function
from Old_man_relic import old_man_relic_function, Blacksmith_of_takoas, forge_capture, university_capture
from unicodedata import category
# Dictionnaire pour le script
from AoE2ScenarioParser.objects.support.area import Area

input_path = All_scenario_link["input_path"]
output_path = All_scenario_link["output_path"]

scenario = AoE2DEScenario.from_file(input_path)
scenario_uuid = scenario.uuid
area = Area.from_uuid(scenario_uuid)
trigger_manager = scenario.trigger_manager
unit_manager =scenario.unit_manager
# Get TC object of all players
unit_manager.filter_units_by_const(unit_consts=[BuildingInfo.TOWN_CENTER.ID])
# Get TC object of only player one and two
unit_manager.filter_units_by_const(unit_consts=[BuildingInfo.TOWN_CENTER.ID], player_list=[PlayerId.ONE, PlayerId.TWO])
# Get all objects of player one except for the villagers
list_flag_A = unit_manager.filter_units_by_const(
    unit_consts=[OtherInfo.FLAG_A.ID],
    blacklist=False,  # <-- When True, everything in the unit_consts list will be excluded instead of included
    player_list=[PlayerId.EIGHT],
)
list_flag_C = unit_manager.filter_units_by_const(
    unit_consts=[OtherInfo.FLAG_C.ID],
    blacklist=False,  # <-- When True, everything in the unit_consts list will be excluded instead of included
    player_list=[PlayerId.EIGHT],
)
list_flag_D = unit_manager.filter_units_by_const(
    unit_consts=[OtherInfo.FLAG_D.ID],
    blacklist=False,  # <-- When True, everything in the unit_consts list will be excluded instead of included
    player_list=[PlayerId.EIGHT],
)
MUSIC_CREDITS = {
    2751: ("You are listening to lambda core, from half life 2", "Kelly Bailey"),
    2750: ("You are listening to Unwished treasure of the ruins", "Snuper dog for this map !!"),
    2752: ("You are listening to Last legs from half life 2", "Kelly Bailey"),
    2753: ("You are listening to Venger", "Perturbator feat Greta Link"),
    2754: ("You are listening to Vortal combat, from half life 2", "Kelly Bailey"),
}


def music_credit(trigger, music_id):
    title, composer = MUSIC_CREDITS[music_id]
    trigger.new_effect.display_instructions(
        source_player=PlayerId.ONE,
        message=f"<WHITE>Now playing : {title} - {composer}",
        display_time=60,
        instruction_panel_position=PanelLocation.BOTTOM,
    )


activation_triggers = {}
def AREA_maker(scenario,flag,x_calculus,y_calculus,name,xs_name):
    lambda_core = 2751
    unwished_treasure = 2750
    venger =2753
    vortal_combat = 2754
    last_two_leg = 2752
    list_flag = unit_manager.filter_units_by_const(
        unit_consts=[flag],
        blacklist=False,  # <-- When True, everything in the unit_consts list will be excluded instead of included
        player_list=[PlayerId.EIGHT],
    )
    for i in range(len(list_flag)):
        x_coordinate = list_flag[i].x
        y_coordinate = list_flag[i].y
        area_x = int(x_coordinate)
        area_y = int(y_coordinate)
        area_x2 = area_x - x_calculus
        area_y2 = area_y + y_calculus
        simple_area = trigger_manager.add_trigger(
            name=f"{name} {i} at {x_coordinate} {y_coordinate}",
            enabled=True,
            looping=False,
            execute_on_load=True,
        )
        simple_area.new_condition.objects_in_area(
            source_player=PlayerId.GAIA,
            quantity=1,
            area_x1=area_x,
            area_y1=area_y,
            area_x2=area_x2,
            area_y2=area_y2,
            object_state=ObjectState.ALMOST_DEAD,
            object_type=ObjectType.MILITARY,
        )
        simple_area.new_condition.or_()
        for p in range(1, 8):
            simple_area.new_condition.objects_in_area(
                source_player=p,
                quantity=1,
                area_x1=area_x,
                area_y1=area_y,
                area_x2=area_x2,
                area_y2=area_y2,
            )
            if p != PlayerId.SEVEN:
                simple_area.new_condition.or_()
        simple_area.new_effect.change_ownership(
            source_player=PlayerId.GAIA,
            target_player=PlayerId.EIGHT,
            area_x1=area_x,
            area_y1=area_y,
            area_x2=area_x2,
            area_y2=area_y2,
            object_type=ObjectType.MILITARY,
        )
        simple_area.new_effect.change_ownership(
            source_player=PlayerId.GAIA,
            target_player=PlayerId.EIGHT,
            area_x1=area_x,
            area_y1=area_y,
            area_x2=area_x2,
            area_y2=area_y2,
            object_type=ObjectType.BUILDING,
        )
        simple_area.new_effect.change_ownership(
            source_player=PlayerId.GAIA,
            target_player=PlayerId.EIGHT,
            area_x1=area_x,
            area_y1=area_y,
            area_x2=area_x2,
            area_y2=area_y2,
            object_list_unit_id=UnitInfo.MONK.ID,
        )
        simple_area.new_effect.change_ownership(
            source_player=PlayerId.GAIA,
            target_player=PlayerId.EIGHT,
            area_x1=area_x,
            area_y1=area_y,
            area_x2=area_x2,
            area_y2=area_y2,
            object_list_unit_id=UnitInfo.MONK.ID,
        )
        simple_area.new_effect.script_call(
            message=xs_name,
        )
        special_area_function(scenario, trigger_manager, x_coordinate, y_coordinate, simple_area)
        if flag == OtherInfo.FLAG_K.ID:
            for p in range (1,8):
                simple_area.new_effect.play_sound(
                    sound_name="ALERT_AREA_WAKE_UP",
                    source_player=p,
                )
            simple_area.new_effect.remove_object(
                area_x1=area_x,
                area_y1=area_y,
                area_x2=area_x2,
                area_y2=area_y2,
                source_player=PlayerId.EIGHT,
                object_list_unit_id=BuildingInfo.PALISADE_WALL.ID,
            )
        if x_coordinate == 211.5 and y_coordinate == 213.5:
            activation_triggers["old_man"] = simple_area
        if x_coordinate == 238.5 and y_coordinate == 204.5:
            activation_triggers["forge"] = simple_area
        if x_coordinate == 139.5 and y_coordinate == 6.5:
            simple_area.new_condition.or_()
            for p in range(1,8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    area_x1=132,
                    area_y1=14,
                    area_x2=139,
                    area_y2=31,
                    quantity=1,
                )
                simple_area.new_condition.or_()
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    area_x1=124,
                    area_y1=24,
                    area_x2=131,
                    area_y2=31,
                    quantity=1,
                )
                if p != PlayerId.SEVEN :
                    simple_area.new_condition.or_()

            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=132,
                area_y1=14,
                area_x2=139,
                area_y2=31,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=132,
                area_y1=14,
                area_x2=139,
                area_y2=31,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=124,
                area_y1=24,
                area_x2=131,
                area_y2=31,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=124,
                area_y1=24,
                area_x2=131,
                area_y2=31,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.script_call(
                message="dry_spawn_L_A_function();"

            )
            simple_area.new_effect.script_call(
                message="dry_spawn_L_B_function();"

            )
            simple_area.new_effect.script_call(
                message="xp_small_increase();"
            )
        if x_coordinate == 238.5 and y_coordinate == 6.5:
            simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=222,
                    area_y1=5,
                    area_x2=238,
                    area_y2=22,
                )
                simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=213,
                    area_y1=15,
                    area_x2=221,
                    area_y2=22,
                )
                simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=222,
                    area_y1=22,
                    area_x2=229,
                    area_y2=31,
                )
                if p != PlayerId.SEVEN:
                    simple_area.new_condition.or_()
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=222,
                area_y1=6,
                area_x2=238,
                area_y2=22,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=222,
                area_y1=6,
                area_x2=238,
                area_y2=22,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=213,
                area_y1=15,
                area_x2=221,
                area_y2=22,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=213,
                area_y1=15,
                area_x2=221,
                area_y2=22,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=222,
                area_y1=22,
                area_x2=229,
                area_y2=31,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=222,
                area_y1=22,
                area_x2=229,
                area_y2=31,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.script_call(
                message="dry_spawn_fortress_A_function();"
            )
            simple_area.new_effect.script_call(
                message="xp_medium_increase();"
            )
            music_credit(simple_area, lambda_core)
            for p in range(1, 8):
                simple_area.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=lambda_core,
                    location_x=103 + p,
                    location_y=0,
                )
                simple_area.new_effect.modify_attribute(
                    source_player=p,
                    object_list_unit_id=lambda_core,
                    object_attributes=ObjectAttribute.TRAIN_SOUND,
                    operation=Operation.SET,
                    quantity=935,
                )
            fort_clear = trigger_manager.add_trigger(
                name="Clear first fortress",
                enabled=False,
                looping=False,
            )
            fort_clear.new_condition.objects_in_area(
                source_player=PlayerId.EIGHT,
                object_group=ObjectClass.TOWER,
                quantity=1,
                inverted=True,
                area_x1=222, area_y1=6, area_x2=238, area_y2=22,
            )
            fort_clear.new_condition.objects_in_area(
                source_player=PlayerId.EIGHT,
                object_group=ObjectClass.TOWER,
                quantity=1,
                inverted=True,
                area_x1=213, area_y1=15, area_x2=221, area_y2=22,
            )
            fort_clear.new_condition.objects_in_area(
                source_player=PlayerId.EIGHT,
                object_group=ObjectClass.TOWER,
                quantity=1,
                inverted=True,
                area_x1=222, area_y1=22, area_x2=229, area_y2=31,
            )
            for p in range(1, 8):
                fort_clear.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=lambda_core,
                    location_x=103 + p,
                    location_y=1,
                )
            simple_area.new_effect.activate_trigger(
                trigger_id=fort_clear.trigger_id,
            )
        if x_coordinate == 229.5 and y_coordinate == 177.5 or x_coordinate == 238.5 and y_coordinate == 141.5 or x_coordinate == 220.5 and y_coordinate == 186.5 or x_coordinate == 229.5 and y_coordinate == 195.5 or x_coordinate == 238.5 and y_coordinate == 204.5 :
            simple_area.new_effect.script_call(
                message="dry_spawn_chief_hut_big_A_function();"
            )
            simple_area.new_effect.script_call(
                message="xp_medium_increase();"
            )
        if x_coordinate == 193.5 and y_coordinate == 186.5 or x_coordinate == 202.5 and y_coordinate == 195.5 or x_coordinate == 175.5 and y_coordinate == 177.5 or x_coordinate == 184.5 and y_coordinate == 177.5 :
            simple_area.new_effect.script_call(
                message="jungle_spawn_river_A_function();"
            )
        if x_coordinate == 121.5 and y_coordinate == 33.5 or x_coordinate == 130.5 and y_coordinate == 42.5 or x_coordinate == 121.5 and y_coordinate == 51.5 or x_coordinate == 112.5 and y_coordinate == 33.5 :
            simple_area.new_effect.script_call(
                message="jungle_spawn_crusader_function();"
            )
        if x_coordinate == 175.5 and y_coordinate == 69.5 or x_coordinate == 184.5 and y_coordinate == 87.5 or x_coordinate == 175.5 and y_coordinate == 96.5 or x_coordinate == 166.5 and y_coordinate == 87.5 :
            simple_area.new_effect.script_call(
                message="jungle_spawn_mill_A_function();"
            )
        if x_coordinate == 67.5 and y_coordinate == 78.5 or x_coordinate == 58.5 and y_coordinate == 87.5 or x_coordinate == 49.5 and y_coordinate == 78.5 or x_coordinate == 58.5 and y_coordinate == 69.5 :
            simple_area.new_effect.script_call(
                message="jungle_spawn_hero_cav_A_function();"
            )
        if x_coordinate == 238.5 and y_coordinate == 204.5 :
            simple_area.new_effect.script_call(
                message="Desert_fortress_1_defence_function();"
            )
            music_credit(simple_area, last_two_leg)
            for p in range(1, 8):
                simple_area.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=last_two_leg,
                    location_x=110 + p,
                    location_y=0,
                )
                simple_area.new_effect.modify_attribute(
                    source_player=p,
                    object_list_unit_id=last_two_leg,
                    object_attributes=ObjectAttribute.TRAIN_SOUND,
                    operation=Operation.SET,
                    quantity=935,
                )
            fort_clear = trigger_manager.add_trigger(
                name="Clear desert fortress",
                enabled=False,
                looping=False,
            )
            for barrack_id in [30018, 29943, 29948, 30017]:
                fort_clear.new_condition.destroy_object(
                    unit_object=barrack_id,
                )
            for p in range(1, 8):
                fort_clear.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=last_two_leg,
                    location_x=110 + p,
                    location_y=1,
                )
            fort_clear.new_effect.activate_trigger(
                trigger_id=dialogue_start["blackmist_forge"].trigger_id,
            )
            fort_clear.new_effect.script_call(
                message="xp_medium_increase();"
            )

            simple_area.new_effect.activate_trigger(
                trigger_id=fort_clear.trigger_id,
            )
        if x_coordinate == 40.5 and y_coordinate == 204.5:
            simple_area.new_condition.or_()
            music_credit(simple_area, unwished_treasure)
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=0,
                    area_y1=204,
                    area_x2=40,
                    area_y2=239,
                )
                simple_area.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=unwished_treasure,
                    location_x=131 + p,
                    location_y=0,
                )
                simple_area.new_effect.modify_attribute(
                    source_player=p,
                    object_list_unit_id=unwished_treasure,
                    object_attributes=ObjectAttribute.TRAIN_SOUND,
                    operation=Operation.SET,
                    quantity=935,
                )
                if p != PlayerId.SEVEN:
                    simple_area.new_condition.or_()
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=0,
                area_y1=204,
                area_x2=40,
                area_y2=239,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=0,
                area_y1=204,
                area_x2=40,
                area_y2=239,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.script_call(
                message="last_defence();"
            )
            simple_area.new_effect.activate_trigger(
                trigger_id=dialogue_start["last"].trigger_id,
            )

            killing_soldier = trigger_manager.add_trigger(
                name="Last area kill monsters",
                enabled=False,
                looping=True,
            )
            killing_soldier.new_condition.timer(
                timer=25
            )
            killing_soldier.new_effect.kill_object(
                source_player=PlayerId.GAIA,
                object_type=ObjectType.MILITARY,
                max_units_affected=150,
                **area.select_entire_map().to_dict()
            )
            killing_soldier.new_effect.kill_object(
                source_player=PlayerId.EIGHT,
                object_type=ObjectType.MILITARY,
                max_units_affected=150,
                **area.select_entire_map().to_dict()
            )

            end_dial_1 = trigger_manager.add_trigger(
                name="End dialogue 1",
                enabled=False,
                looping=False,
            )
            end_dial_1.new_condition.timer(
                timer=15
            )
            end_dial_1.new_effect.display_instructions(
                source_player=PlayerId.ONE,
                message="<BLUE>John : We DID it ! We are victorious, our journey has come to an end",
                display_time=15,
                object_list_unit_id=UnitInfo.HAND_CANNONEER.ID,
                instruction_panel_position=PanelLocation.MIDDLE,
            )

            end_dial_2 = trigger_manager.add_trigger(
                name="End dialogue 2",
                enabled=False,
                looping=False,
            )
            end_dial_2.new_condition.timer(
                timer=30
            )
            end_dial_2.new_effect.display_instructions(
                source_player=PlayerId.ONE,
                message="<BLUE>John : Everyone gather your bags and mules, take the gold, the treasure, everything ! It's OURS NOW !!!",
                display_time=15,
                object_list_unit_id=UnitInfo.HAND_CANNONEER.ID,
                instruction_panel_position=PanelLocation.BOTTOM,
            )

            final_victory = trigger_manager.add_trigger(
                name="Final victory",
                enabled=False,
                looping=False,
            )
            final_victory.new_condition.timer(
                timer=45
            )
            for p in range(1, 8):
                final_victory.new_effect.declare_victory(
                    source_player=p,
                    enabled=1,
                )

            last_clear = trigger_manager.add_trigger(
                name="Last area clear",
                enabled=False,
                looping=False,
            )
            last_clear.new_condition.destroy_object(
                unit_object=55649,
            )
            for p in range(1, 8):
                last_clear.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=unwished_treasure,
                    location_x=131 + p,
                    location_y=1,
                )
            last_clear.new_effect.clear_instructions(
                instruction_panel_position=PanelLocation.TOP
            )
            last_clear.new_effect.clear_instructions(
                instruction_panel_position=PanelLocation.MIDDLE
            )
            last_clear.new_effect.clear_instructions(
                instruction_panel_position=PanelLocation.BOTTOM
            )
            last_clear.new_effect.display_instructions(
                source_player=PlayerId.TWO,
                message="<RED>Garry : LOOK ! The curse, it's fading away ! The monsters, they all start dying !",
                display_time=15,
                object_list_unit_id=UnitInfo.MERCHANT.ID,
                instruction_panel_position=PanelLocation.TOP,
            )
            last_clear.new_effect.kill_object(
                source_player=PlayerId.EIGHT,
                object_list_unit_id=BuildingInfo.BARRACKS.ID,
                **area.select_entire_map().to_dict(),
            )
            last_clear.new_effect.activate_trigger(trigger_id=killing_soldier.trigger_id)
            last_clear.new_effect.activate_trigger(trigger_id=end_dial_1.trigger_id)
            last_clear.new_effect.activate_trigger(trigger_id=end_dial_2.trigger_id)
            last_clear.new_effect.activate_trigger(trigger_id=final_victory.trigger_id)

            simple_area.new_effect.activate_trigger(
                trigger_id=last_clear.trigger_id,
            )
        if x_coordinate == 211.5 and y_coordinate == 213.5:
            simple_area.new_effect.script_call(
                message="Jungle_fortress_big_function();"
            )
            music_credit(simple_area, vortal_combat)
            for p in range(1, 8):
                simple_area.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=vortal_combat,
                    location_x=124 + p,
                    location_y=0,
                )
                simple_area.new_effect.modify_attribute(
                    source_player=p,
                    object_list_unit_id=vortal_combat,
                    object_attributes=ObjectAttribute.TRAIN_SOUND,
                    operation=Operation.SET,
                    quantity=935,
                )
            fort_clear = trigger_manager.add_trigger(
                name="Clear jungle fortress",
                enabled=False,
                looping=False,
            )
            fort_clear.new_effect.script_call(
                message="xp_medium_increase();"
            )
            for barrack_id in [35368, 35372]:
                fort_clear.new_condition.destroy_object(
                    unit_object=barrack_id,
                )
            for p in range(1, 8):
                fort_clear.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=vortal_combat,
                    location_x=124 + p,
                    location_y=1,
                )
            fort_clear.new_effect.activate_trigger(
                trigger_id=dialogue_start["jungle"].trigger_id,
            )
            simple_area.new_effect.activate_trigger(
                trigger_id=fort_clear.trigger_id,
            )
        if x_coordinate == 130.5 and y_coordinate == 114.5:
            simple_area.new_effect.script_call(
                message="Mid_area_defence_function();"
            )
            simple_area.new_effect.activate_trigger(
                trigger_id=dialogue_start["middle"].trigger_id,
            )
            music_credit(simple_area, venger)
            for p in range(1, 8):
                simple_area.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=venger,
                    location_x=117 + p,
                    location_y=0,
                )
                simple_area.new_effect.modify_attribute(
                    source_player=p,
                    object_list_unit_id=venger,
                    object_attributes=ObjectAttribute.TRAIN_SOUND,
                    operation=Operation.SET,
                    quantity=935,
                )
            area_x = 6
            area_y = 114
            area_x2 = 130
            area_y2 = 130
            simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=area_x,
                    area_y1=area_y,
                    area_x2=area_x2,
                    area_y2=area_y2,
                )
                if p != PlayerId.SEVEN:
                    simple_area.new_condition.or_()
                    # Horrible pratice do not do it !
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=area_x,
                area_y1=area_y,
                area_x2=area_x2,
                area_y2=area_y2,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=area_x,
                area_y1=area_y,
                area_x2=area_x2,
                area_y2=area_y2,
                object_type=ObjectType.BUILDING,
            )
            area_x = 114
            area_y = 114
            area_x2 = 130
            area_y2 = 238
            simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=area_x,
                    area_y1=area_y,
                    area_x2=area_x2,
                    area_y2=area_y2,
                )
                if p != PlayerId.SEVEN:
                    simple_area.new_condition.or_()
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=area_x,
                area_y1=area_y,
                area_x2=area_x2,
                area_y2=area_y2,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=area_x,
                area_y1=area_y,
                area_x2=area_x2,
                area_y2=area_y2,
                object_type=ObjectType.BUILDING,
            )
            fort_clear = trigger_manager.add_trigger(
                name="Clear mid area",
                enabled=False,
                looping=False,
            )
            for barrack_id in [24080, 24079, 24078, 24077, 24076, 24081, 24082, 24085, 24086, 24087, 24088]:
                fort_clear.new_condition.destroy_object(
                    unit_object=barrack_id,
                )
            for p in range(1, 8):
                fort_clear.new_effect.create_object(
                    source_player=p,
                    object_list_unit_id=venger,
                    location_x=117 + p,
                    location_y=1,
                )
            simple_area.new_effect.activate_trigger(
                trigger_id=fort_clear.trigger_id,
            )
        if x_coordinate == 238.5 and y_coordinate == 24.5 :
            simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=231,
                    area_y1=24,
                    area_x2=238,
                    area_y2=49,
                )
                if p != PlayerId.SEVEN:
                    simple_area.new_condition.or_()
            simple_area.new_condition.or_()
            for p in range(1, 8):
                simple_area.new_condition.objects_in_area(
                    source_player=p,
                    quantity=1,
                    area_x1=222,
                    area_y1=33,
                    area_x2=230,
                    area_y2=40,
                )
                if p != PlayerId.SEVEN:
                    simple_area.new_condition.or_()
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=231,
                area_y1=24,
                area_x2=238,
                area_y2=49,
                object_type=ObjectType.BUILDING,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=231,
                area_y1=24,
                area_x2=238,
                area_y2=49,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=222,
                area_y1=23,
                area_x2=229,
                area_y2=40,
                object_type=ObjectType.MILITARY,
            )
            simple_area.new_effect.change_ownership(
                source_player=PlayerId.GAIA,
                target_player=PlayerId.EIGHT,
                area_x1=222,
                area_y1=23,
                area_x2=229,
                area_y2=40,
                object_type=ObjectType.BUILDING,
            )
        if x_coordinate == 184.5 and y_coordinate == 6.5:
            simple_area.new_effect.script_call(
                message="xp_medium_increase();"
            )

print(list_flag_A)
Gaia_change = trigger_manager.add_trigger(
        name=f"Everything become GAIA",
        enabled=True,
        looping=False,
        execute_on_load=True,
    )
Gaia_change.new_effect.script_call(
    message="setup_orange_unit();"
)
for p in range (1,8):
    Gaia_change.new_effect.enable_disable_technology(
        source_player=p,
        technology=TechInfo.SPIES_AND_TREASON.ID,
        enabled=False
    )
    Gaia_change.new_effect.enable_disable_technology(
        source_player=p,
        technology=TechInfo.MURDER_HOLES.ID,
        enabled=True,
    )
    Gaia_change.new_effect.research_technology(
        source_player=p,
        technology=TechInfo.MURDER_HOLES.ID,
        force_research_technology=True,
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 11,
        area_y1 = 5,
        area_x2 = 239,
        area_y2 = 238,
        object_type=ObjectType.MILITARY
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 11,
        area_y1 = 5,
        area_x2 = 239,
        area_y2 = 238,
        object_type=ObjectType.BUILDING
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 0,
        area_y1 = 12,
        area_x2 = 10,
        area_y2 = 239,
        object_type=ObjectType.BUILDING,
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 0,
        area_y1 = 12,
        area_x2 = 10,
        area_y2 = 239,
        object_type=ObjectType.MILITARY,
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 0,
        area_y1 = 12,
        area_x2 = 10,
        area_y2 = 239,
        object_list_unit_id=UnitInfo.MONK.ID,
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 0,
        area_y1 = 12,
        area_x2 = 10,
        area_y2 = 239,
        object_list_unit_id=UnitInfo.MISSIONARY.ID,
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 11,
        area_y1 = 5,
        area_x2 = 239,
        area_y2 = 238,
        object_list_unit_id=UnitInfo.MISSIONARY.ID,
    )
Gaia_change.new_effect.change_ownership(
        source_player=PlayerId.EIGHT,
        target_player=PlayerId.GAIA,
        area_x1 = 11,
        area_y1 = 5,
        area_x2 = 239,
        area_y2 = 238,
        object_list_unit_id=UnitInfo.MONK.ID,
    )
disable_list = [BuildingInfo.BLACKSMITH.ID,BuildingInfo.UNIVERSITY.ID]
setup_map = trigger_manager.add_trigger(
        name=f"Setup map",
        enabled=True,
        looping=False,
        execute_on_load=True,
    )
setup_map.new_effect.enable_disable_object(
    source_player=PlayerId.SIX,
    object_list_unit_id=BuildingInfo.OUTPOST.ID,
    enabled=False,
)
for p in range (1,8):
    for disable in range (len(disable_list)):
        disable_id = disable_list[disable]
        setup_map.new_effect.enable_disable_object(
            source_player=p,
            object_list_unit_id=disable_id,
            enabled=False,
        )
        setup_map.new_effect.enable_disable_technology(
            source_player=p,
            technology=TechInfo.CARTOGRAPHY.ID,
            enabled=True,
        )
        setup_map.new_effect.research_technology(
            source_player=p,
            technology=TechInfo.CARTOGRAPHY.ID,
            force_research_technology=True,
        )
gaia_buff = trigger_manager.add_trigger(
        name=f"GAIA BUFF",
        enabled=True,
        looping=False,
        execute_on_load=True,
    )
gaia_buff.new_condition.script_call(
    xs_function="gaia_buff_check();",
)
gaia_buff.new_effect.change_object_attack()
blackmist_arrival, blackmist_forge = the_blackmist(scenario)
dialogue_start = {
    "blackmist_forge": blackmist_forge,
    "middle": middle_area(scenario),
    "jungle": jungle_fortress(scenario),
    "last": last_area(scenario),
}
first_fortress_approach = trigger_manager.add_trigger(
    name="First fortress approach",
    enabled=True,
    looping=False,
)
for p in range(1, 8):
    first_fortress_approach.new_condition.objects_in_area(
        source_player=p,
        quantity=1,
        area_x1=195,
        area_y1=0,
        area_x2=239,
        area_y2=40,
    )
    if p != PlayerId.SEVEN:
        first_fortress_approach.new_condition.or_()
first_fortress_approach.new_effect.activate_trigger(
    trigger_id=the_first_fortress(scenario).trigger_id,
)
blackmist_approach = trigger_manager.add_trigger(
    name="Blackmist approach",
    enabled=True,
    looping=False,
)
for p in range(1, 8):
    blackmist_approach.new_condition.objects_in_area(
        source_player=p,
        quantity=1,
        area_x1=204,
        area_y1=186,
        area_x2=239,
        area_y2=239,
    )
    if p != PlayerId.SEVEN:
        blackmist_approach.new_condition.or_()
blackmist_approach.new_effect.activate_trigger(
    trigger_id=blackmist_arrival.trigger_id,
)
flag_list = [(OtherInfo.FLAG_A.ID,7,7,"Simple area","area_reach_tracker_small();"),(OtherInfo.FLAG_C.ID,25,16,"3x2 area ","area_reach_tracker_big();"),(OtherInfo.FLAG_B.ID,16,16,"Bigger square ","area_reach_tracker_medium();"),
             (OtherInfo.FLAG_D.ID,16,25,"2x3 area ","area_reach_tracker_big();"),(OtherInfo.FLAG_G.ID,34,16,"3x4 area ","area_reach_tracker_very_big();"),(OtherInfo.FLAG_H.ID,16,34,"4x3 area ","area_reach_tracker_very_big();")
             ,(OtherInfo.FLAG_E.ID,7,16,"1x2 area","area_reach_tracker_small();"),(OtherInfo.FLAG_F.ID,16,7,"1x2 area","area_reach_tracker_small();"),(OtherInfo.FLAG_I.ID,25,25,"Big area","area_reach_tracker_very_big();"),(OtherInfo.FLAG_J.ID,25,34,"very Big area","area_reach_tracker_very_big();")
             ,(OtherInfo.FLAG_K.ID,16,16,"ALERT square","area_reach_tracker_very_big();"),(OtherInfo.FLAG_O.ID,25,41,"extreme area","area_reach_tracker_very_big();")]
for m in range (len(flag_list)):
    flag, x , y, name, XS= flag_list[m]
    AREA_maker(
        scenario,
        name=name,
        x_calculus=x,
        y_calculus=y,
        flag=flag,
        xs_name=XS,
    )


xs_function(scenario,trigger_manager)
danger_level(scenario,trigger_manager)

#------------------------------------ CLASS SETUP -------------------------------

John_Galverb(scenario,trigger_manager)
Gary_buerg(scenario,trigger_manager)
Gary_buerg_xs(scenario,trigger_manager)
Markus_skioliose_XS(scenario,trigger_manager)
Markus_skoliose(scenario,trigger_manager)
Morange_legellan_xs(scenario,trigger_manager)
Morange_legellan(scenario,trigger_manager)
hamish_davelton_xs(scenario,trigger_manager)
Hamish_davelton(scenario,trigger_manager)
warmer_stephano_xs(scenario, trigger_manager)
Warmer_stephano(scenario,trigger_manager)
harris_galvas_xs(scenario,trigger_manager)
Haris_galvas(scenario,trigger_manager)
XP_BONUS_RULE()
xs_old_man_relic(scenario,trigger_manager)
old_man_relic_function(scenario,trigger_manager,activation_triggers)
xs_forge(scenario,trigger_manager)
forge_capture(scenario, trigger_manager)
university_capture(scenario, trigger_manager)
Blacksmith_of_takoas(scenario,trigger_manager,activation_triggers)
#------------------------------------ Area spawn setup -------------------------------
wave_activation(scenario)
area_open(scenario,trigger_manager)
spawn_zone_list = ["dry_spawn_chief_hut_big_A", "dry_spawn_knight_A", "dry_spawn_knight_B",
                   "dry_spawn_fortress_A", "dry_spawn_L_A", "dry_spawn_L_B",
                   "jungle_spawn_river_A", "jungle_spawn_mill_A", "jungle_spawn_hero_cav_A",
                   "jungle_spawn_crusader"]
xs_function_creator(scenario, spawn_zone_list)
orange_unit_xs(scenario,trigger_manager)
danger_upgrade(scenario)
handbook(scenario,trigger_manager)

level_display(scenario,trigger_manager)

for cfg in spawn_data_wave:
    wave_function(
        scenario,
        trigger_manager,
        vector=cfg.main_vector,
        second_area_vector=cfg.second_area_vector,
        unit=cfg.unit,
        danger_level=cfg.danger_level,
        quantity=cfg.quantity,
        spawn_rate=cfg.spawn_rate,
        rule_name=cfg.rule_name,
    )
danger_rule_spawn(
    scenario,
    trigger_manager,
    configs=spawn_data_wave,   # on passe toute la liste
    rule_name=cfg.rule_name,
)


for p in range (1,8):
    age_tech = [TechInfo.FEUDAL_AGE.ID,TechInfo.CASTLE_AGE.ID,TechInfo.IMPERIAL_AGE.ID]
    xs_call = ["feudal_age_reached();","castle_age_reached();","imperial_age_reached();"]
    for i in range (len(age_tech)):
        xs = xs_call[i]
        tech_id = age_tech[i]
        age_check = trigger_manager.add_trigger(
            name=xs,
            enabled=True,
            looping=False,
            execute_on_load=True,
        )
        age_check.new_condition.research_technology(
            source_player=p,
            technology=tech_id,
        )
        age_check.new_effect.script_call(
            message=xs,
        )
        age_check.new_effect.deactivate_trigger(
            trigger_id=age_check.trigger_id,
        )
barrack_function(scenario)
start_of_the_game(scenario=scenario)
ai_kick(scenario=scenario)
scenario.write_to_file(output_path)
main(output_path)