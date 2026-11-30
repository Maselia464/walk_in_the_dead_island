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
from AoE2ScenarioParser import scenarios
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
# Information about terrain IDs
from AoE2ScenarioParser.datasets.terrains import TerrainId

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

from unicodedata import category
# Dictionnaire pour le script
from AoE2ScenarioParser.objects.support.area import Area


def xs_function(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_level_function = f"""//XS script for security breach in ruin, feel free to read it to crack the map\n
int pop_cap_res = 32;
float up_value = 0;
float gary_atk_bonus = 1.0;"""

    for p in range(1, 8):
        xs_level_function += f"""
int P{p}_KILL = 0; //Keep track of the kill P{p} made
int previous_value_P{p} = 0; //used for the IF condition to detect if P{p} made a new kill
int chief_tent_skillpoint_{p} = 0;
int command_post_skillpoint_{p} = 0;
int skill_point_player_{p} = 0 ;
int P{p}_level = 0;
int P{p}_five_level_treshold = 5;
int P{p}_ten_level_treshold = 10;
int P{p}_fifty_level_treshold = 15;
float P{p}_required_XP = 36;
float XP_P{p} = 0; // The value for P{p} XP and level
float XP_value_P{p} = 1.0; // The value of XP P{p} receive after each kill, this value is meant to be changed by outside factor
float P{p}_XP_increase = 1.20;
float more_pop_P{p} = 0.0;
float bonus_pop_P{p} = 0.0;


    """
        # XS AURA FUNCTION
    xs_level_function += """
    bool xsAddAura(
    int auraUnit = -1, /* unit to add the aura to */
    int affectedUnit = -1, /* unit or unit class (9xx) to be affected by the aura */
    int player = -1, /* aura unit player, does not work with -1, make multiple calls to all players instead */
    int attribute = -1, /* aura attribute, not all attributes supported by auras */
    float value = 0, /* aura value */ 
    float range = 0,  /* aura range */
    int auraEffectsBitField = 0, /* bit field for aura effects, constants are provided, add them together for multiple effects */
    int targetDiplomacy = 0, /* aura target diplomacy, controls what diplomacy target unit needs to be to be affected, constants are provided */
    int tempAuraDuration = 0, /* only works with cAuraEffectBitTemporary effect, specifies how long the temp aura lasts in seconds */
    int tempAuraCooldown = 0, /* only works with cAuraEffectBitTemporary effect, specifies how long the cooldown period lasts is in seconds */
    int unitsInRangeToTurnOn = 1, /* how many units need to be in range for aura to turn on */
    bool affectSelf = false /* if set makes aura affect auraUnit instead, affectedUnit still needs to be in range to activate */
) {
    /* Function adds an aura to the provided unit based on a your config. 
    Note that adding auras "freezes" the unit for further non task modifications.
    To work around that can respawn the unit or do a double replace with another unit and itself.
    Adding an aura to a unit of the same player that already has an aura for the same attribute and affectedUnit will overwrite it instead.
    Function returns `true` if function parameter validation passed and `false` if it did not (no aura added). */

    /* Validation */
    if (auraUnit < 0 || affectedUnit < 0 || player < 0 || player > 8) {
        return (false);
    }
    if (range < 0 || auraEffectsBitField < 0 || targetDiplomacy < 0 || targetDiplomacy > 6 
        || unitsInRangeToTurnOn < 0 || tempAuraDuration < 0 || tempAuraCooldown < 0) {
        return (false);
    }

    /* Handling gaia player */
    int setCommand = cSetAttribute;
    if (player == 0) {
        setCommand = cGaiaSetAttribute;
    }

    /* Setting right combat ability flags */
    float ca = xsGetObjectAttribute(player, auraUnit, cCombatAbility);
    if (ca < 0) {
        ca = 0;
    }
    float caMod = 0;
    float auraBit = (ca / 32) % 2;
    if (auraBit == 0) {
        caMod = 32;
    }
    float selfBit = (ca / 64) % 2;
    if (affectSelf && selfBit == 0) {
        caMod = caMod + 64;
    } else if (affectSelf == false && selfBit == 1) {
        caMod = caMod - 64;
    }
    if (caMod != 0) {
        xsEffectAmount(setCommand, auraUnit, cCombatAbility, ca + caMod, player);
    }

    /* Setting temporary aura values if enabled */
    int tempEffectBit = (auraEffectsBitField / 8) % 2;
    if (tempEffectBit == 1) {
        float maxCharge = 1;
        float cdRatio = 1000;
        if (tempAuraCooldown > 0) {
            float tacf = tempAuraCooldown;
            cdRatio = maxCharge / tacf;
        }
        xsEffectAmount(setCommand, auraUnit, cMaxCharge, maxCharge, player);
        xsEffectAmount(setCommand, auraUnit, cRechargeRate, cdRatio, player);
        xsEffectAmount(setCommand, auraUnit, cChargeEvent, 0.0 + tempAuraDuration, player);
        xsEffectAmount(setCommand, auraUnit, cChargeType, -3.0, player);
    }

    /* Setting aura task */
    xsResetTaskAmount();
    xsTaskAmount(cTaskAttrWorkValue1, value);
    xsTaskAmount(cTaskAttrWorkValue2, 0.0 + unitsInRangeToTurnOn);
    xsTaskAmount(cTaskAttrWorkRange, range);
    xsTaskAmount(cTaskAttrSearchWaitTime, 0.0 + attribute);
    xsTaskAmount(cTaskAttrCombatLevelFlag, 0.0 + auraEffectsBitField);
    xsTaskAmount(cTaskAttrOwnerType, 0.0 + targetDiplomacy);
    xsTask(auraUnit, 155, affectedUnit, player);

    return (true);
}

bool xsRemoveAura(
    int auraUnit = -1, /* unit from which remove the aura */
    int affectedUnit = -1, /* unit or unit class (9xx) to be affected by the aura */
    int player = -1, /* aura unit player, does not work with -1, make multiple calls to all players instead */
    int attribute = -1, /* aura attribute, not all attributes supported by auras */
    bool removeTempAuraAttributes = false, /* if set removes temp aura attributes from unit */
    bool removeAllAuraAbilities = false /* if set removes unit aura ability disabling all auras and removing indicators */
) { 
    /* Function removes the aura added by xsAddAura. Leaves combat ability unchanged. 
    Removing auras "freezes" the unit for further non task modifications.
    Function returns `true` if function parameter validation passed and `false` if it did not (no aura removed). */

    /* Validation */
    if (auraUnit < 0 || affectedUnit < 0 || player < 0 || player > 8) {
        return (false);
    }

    /* Handling gaia player */
    int setCommand = cSetAttribute;
    if (player == 0) {
        setCommand = cGaiaSetAttribute;
    }

    /* Remove temporary aura values */
    if (removeTempAuraAttributes) {
        float ct = xsGetObjectAttribute(player, auraUnit, cChargeType);
        if (ct == -3) {
            xsEffectAmount(setCommand, auraUnit, cMaxCharge, 0.0, player);
            xsEffectAmount(setCommand, auraUnit, cRechargeRate, 0.0, player);
            xsEffectAmount(setCommand, auraUnit, cChargeEvent, 0.0, player);
            xsEffectAmount(setCommand, auraUnit, cChargeType, 0.0, player);
        }
    }

    /* Remove combat ability */
    if (removeAllAuraAbilities) {
        float ca = xsGetObjectAttribute(player, auraUnit, cCombatAbility);
        float caMod = 0;
        float auraBit = (ca / 32) % 2;
        if (auraBit == 1) {
            caMod = -32;
        }
        float selfBit = (ca / 64) % 2;
        if (selfBit == 1) {
            caMod = caMod - 64;
        }
        if (caMod != 0) {
            xsEffectAmount(setCommand, auraUnit, cCombatAbility, ca + caMod, player);
        }
    }

    /* Setting aura task */
    xsTaskAmount(cTaskAttrSearchWaitTime, 0.0 + attribute);
    xsRemoveTask(auraUnit, 155, affectedUnit, player);

    return (true);
}

extern const int cAuraEffectBitMultiply = 1; /* if not added, value is added instead */
extern const int cAuraEffectBitCircular = 2; /* if not added, aura is square shaped */
extern const int cAuraEffectBitRangeIndicator = 4;
extern const int cAuraEffectBitTemporary = 8;
extern const int cAuraEffectBitAppliedWhenActivatedOnly = 16; /* only works with cAuraEffectBitTemporary */
extern const int cAuraEffectBitAdvancedRangeIndicator = 32;

extern const int cAuraDiplomacyAll = 0;
extern const int cAuraDiplomacyYou = 1;
extern const int cAuraDiplomacyNeutralEnemy = 2;
extern const int cAuraDiplomacyGaia = 3;
extern const int cAuraDiplomacyGaiaYouAlly = 4;
extern const int cAuraDiplomacyGaiaNeutralAlly = 5;
extern const int cAuraDiplomacyAllButYou = 6;
    """

    xs_level_function += """
int kill_res = 20; //The id of the Unit killed in resource
rule setup_variable
    active
    minInterval 1
    maxInterval 1 
    {
        xsSetTriggerVariable(1, P1_level);
        xsSetTriggerVariable(2, P1_required_XP);
        xsSetTriggerVariable(3, XP_P1);

        xsSetTriggerVariable(4, P2_level);
        xsSetTriggerVariable(5, P2_required_XP);
        xsSetTriggerVariable(6, XP_P2);

        xsSetTriggerVariable(7, P3_level);
        xsSetTriggerVariable(8, P3_required_XP);
        xsSetTriggerVariable(9, XP_P3);

        xsSetTriggerVariable(10, P4_level);
        xsSetTriggerVariable(11, P4_required_XP);
        xsSetTriggerVariable(12, XP_P4);

        xsSetTriggerVariable(13, P5_level);
        xsSetTriggerVariable(14, P5_required_XP);
        xsSetTriggerVariable(15, XP_P5);

        xsSetTriggerVariable(16, P6_level);
        xsSetTriggerVariable(17, P6_required_XP);
        xsSetTriggerVariable(18, XP_P6);

        xsSetTriggerVariable(19, P7_level);
        xsSetTriggerVariable(20, P7_required_XP);
        xsSetTriggerVariable(21, XP_P7);
        xsDisableSelf();
    }    
    """

    for p in range(1, 8):
        XS_general_ID = [900, 936, 944, 912, 947, 923, 906, 912, 947]
        melee_general_ID = [906, 912, 947]
        xs_to_add_five = None
        xs_to_add_fifty = None
        xs_to_add_ten = None
        if p == PlayerId.ONE:
            variable_1 = 1
            variable_2 = 2
            variable_3 = 3
            xs_to_add_five = f"""
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
skill_point_player_{p} = xsPlayerAttribute(tracked_player_P{p}, 498);
skill_point_player_{p} = skill_point_player_{p} + 1;
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 498, skill_point_player_{p});
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
"""

        elif p == PlayerId.TWO:
            variable_1 = 4
            variable_2 = 5
            variable_3 = 6
            xs_to_add_five = f"""
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
"""

            xs_to_add_fifty = f"""
gary_atk_bonus = gary_atk_bonus + 1;
"""

        elif p == PlayerId.THREE:
            variable_1 = 7
            variable_2 = 8
            variable_3 = 9
            xs_to_add_five = f"""
int outpost_bonus = xsGetObjectCount(tracked_player_P{p},{BuildingInfo.OUTPOST.ID});
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1 + outpost_bonus;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1 + outpost_bonus;
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
            """
            xs_to_add_ten = f"""
skill_point_player_{p} = xsPlayerAttribute(tracked_player_P{p}, 498);
skill_point_player_{p} = skill_point_player_{p} + 1;
P{p}_ten_level_treshold = P{p}_ten_level_treshold + 10 ;
"""

        elif p == PlayerId.FOUR:
            variable_1 = 10
            variable_2 = 11
            variable_3 = 12
            xs_to_add_five = f"""
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
            """
            xs_to_add_ten = f"""
skill_point_player_{p} = xsPlayerAttribute(tracked_player_P{p}, 498);
skill_point_player_{p} = skill_point_player_{p} +1;
xsSetPlayerAttribute(tracked_player_P{p}, 498, skill_point_player_{p});
P{p}_ten_level_treshold = P{p}_ten_level_treshold + 10 ;
"""
        elif p == PlayerId.FIVE:
            variable_1 = 13
            variable_2 = 14
            variable_3 = 15
            xs_to_add_five = f"""
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
            """
        elif p == PlayerId.SIX:
            variable_1 = 16
            variable_2 = 17
            variable_3 = 18
            xs_to_add_five = f"""
int warmer_stephano = xsGetWorldPlayerId(6); 
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
xsEffectAmount(cMulAttribute,952, {ObjectAttribute.HIT_POINTS}, 1.10, warmer_stephano);
xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, 256*3 + 2, warmer_stephano);
xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, 256*4 + 2, warmer_stephano);
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
            """
            xs_to_add_ten = f"""
if (P{p}_ten_level_treshold <= 40)  {{
skill_point_player_{p} = xsPlayerAttribute(tracked_player_P{p}, 498);
skill_point_player_{p} = skill_point_player_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 498, skill_point_player_{p});
P{p}_ten_level_treshold = P{p}_ten_level_treshold + 10 ;
}}
"""
        elif p == PlayerId.SEVEN:
            variable_1 = 19
            variable_2 = 20
            variable_3 = 21
            xs_to_add_five = f"""
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499);
command_post_skillpoint_{p} = command_post_skillpoint_{p} + 1;
chief_tent_skillpoint_{p} = chief_tent_skillpoint_{p} + 1;
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
            """
        else:
            variable_1 = 0
            variable_2 = 0
            variable_3 = 0
            xs_to_add_five = f"""
command_post_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 500); 
chief_tent_skillpoint_{p} = xsPlayerAttribute(tracked_player_P{p}, 499); 
xsSetPlayerAttribute(tracked_player_P{p}, 499, chief_tent_skillpoint_{p}) ;
xsSetPlayerAttribute(tracked_player_P{p}, 500, command_post_skillpoint_{p}) ;
P{p}_five_level_treshold = P{p}_five_level_treshold + 5;
            """
        xs_level_function += f"""




rule XP_tracker_P{p}
    active
    minInterval 1
    maxInterval 1 
{{

    int tracked_player_P{p} = xsGetWorldPlayerId({p});
    P{p}_KILL = xsPlayerAttribute(tracked_player_P{p}, kill_res);

    if (previous_value_P{p} < P{p}_KILL) 
    {{
        previous_value_P{p} = previous_value_P{p} + 1; //Is increase BY 1 until it's equal to P{p}_KILL

        xsSetTriggerVariable({variable_3}, XP_P{p});
        XP_P{p} = XP_P{p} + XP_value_P{p}; //GIVE THE XP
    }}    
}}
"""
        xs_level_function += f"""
rule P{p}_level_function
    active
    minInterval 1
    maxInterval 1 
{{

    if (XP_P{p} >= P{p}_required_XP) 
    {{
        //XP_P{p} = 0; //Not anymore due to balancing
        int tracked_player_P{p} = xsGetWorldPlayerId({p});

        P{p}_level = P{p}_level + 1;
        P{p}_required_XP = P{p}_required_XP * P{p}_XP_increase;

        more_pop_P{p} = xsPlayerAttribute(tracked_player_P{p}, pop_cap_res);
        bonus_pop_P{p} = more_pop_P{p} + 5;

        xsSetPlayerAttribute(tracked_player_P{p}, pop_cap_res, bonus_pop_P{p});

        xsSetTriggerVariable({variable_1}, P{p}_level);

        xsSetTriggerVariable({variable_2}, P{p}_required_XP);

        xsSetTriggerVariable({variable_3}, XP_P{p});
        up_value = up_value + 0.25;
    }}"""
        if xs_to_add_five != None:
            xs_level_function += f"""
        if (P{p}_level >= P{p}_five_level_treshold) {{
            {xs_to_add_five}
        }}"""
        if xs_to_add_ten != None:
            xs_level_function += f"""
        if (P{p}_level >= P{p}_ten_level_treshold) {{
            {xs_to_add_ten}
        }}"""
        if xs_to_add_fifty != None:
            xs_level_function += f"""
        if (P{p}_level >= P{p}_fifty_level_treshold) {{
            {xs_to_add_fifty}
        }}

"""

        xs_level_function += f"""
}}
    """
    with open(xs_input_path, "w") as script_sister_land_pine:
        script_sister_land_pine.write(xs_level_function)
    return xs_level_function


def danger_level(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_script_area = """
float Age_up_value = 0.0;
float area_reached_value = 0.0;
void area_reach_tracker_small () {
area_reached_value = area_reached_value + 1;
}
void area_reach_tracker_medium () {
area_reached_value = area_reached_value + 2;
}
void area_reach_tracker_big () {
area_reached_value = area_reached_value + 3;
}
void area_reach_tracker_very_big () {
area_reached_value = area_reached_value + 4;
}

void feudal_age_reached (){
    Age_up_value = Age_up_value + 2;
}

void castle_age_reached (){
    Age_up_value = Age_up_value + 4;
}
void imperial_age_reached (){
    Age_up_value = Age_up_value + 5;
}
    float danger_level = 0.0;
    rule danger_level_operation
    //Minimum time between the execution of the rule
    minInterval 150
    maxInterval 150
    active
    {
    //Status of the rule when the game start, rule is activated in the danger rule function

    danger_level = area_reached_value + up_value + Age_up_value;
    xsSetTriggerVariable(25, danger_level);
    xsDisableSelf();
    }
"""
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_script_area)


def danger_rule_spawn(scenario, trigger_manager, configs, rule_name):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_script_danger_rule = """
bool boss_active = false;

//This rule is just a huge IF ELIF, every 5 minutes a check is done to see which spawn rule can be fired
rule danger_level_spawn_trigger
//Minimum time between the execution of the rule
minInterval 1200
maxInterval 1200
//Status of the rule when the game start, rule is activated in the danger rule function
active
//This is the brace of the rule 
{
    xsEnableRule("danger_level_operation");
    if (danger_level >= 300) {
        xsSetRuleMinIntervalSelf(480);
        xsSetRuleMaxIntervalSelf(480);
        }
    else if (danger_level >= 150) {
        xsSetRuleMinIntervalSelf(600);
        xsSetRuleMaxIntervalSelf(600);
    }
    else {
        xsSetRuleMinIntervalSelf(900);
        xsSetRuleMaxIntervalSelf(900);
    }
    """
    for i, cfg in enumerate(configs):
        min_danger_level, max_danger_level = cfg.danger_level
        xs_script_danger_rule += f"""
float minimum_danger_level_{cfg.rule_name} = {min_danger_level};
float maximum_danger_level_{cfg.rule_name} = {max_danger_level};
bool can_we_activate_{cfg.rule_name} = (minimum_danger_level_{cfg.rule_name} <= danger_level) && (maximum_danger_level_{cfg.rule_name} >= danger_level) && (boss_active == false) ;

            """
    for i, cfg in enumerate(configs):
        xs_script_danger_rule += f"""
        """
        if i == 0:
            xs_script_danger_rule += f"""        
if (can_we_activate_{cfg.rule_name} == true) {{
    xsEnableRule("{cfg.rule_name}");
    return;
}}
"""
        else:
            xs_script_danger_rule += f"""
else if (can_we_activate_{cfg.rule_name} == true) {{
    xsEnableRule("{cfg.rule_name}");
    return;
            }}

"""
    xs_script_danger_rule += "\n}"
    # This part handle boss special rules for condition

    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_script_danger_rule)


# ----------------- For john Galver

def john_galverg_XS():
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    XS_general_ID = [900, 936, 944, 947, 955, 913, 923, 906, 912]
    melee_general_ID = [906, 912, 947]
    size = len(XS_general_ID)
    txt_array_name = '"class_id_unit"'
    xs_array = f"class_id_units = xsArrayCreateInt({size}, 0, {txt_array_name});\n"
    for i in range(len(XS_general_ID)):
        class_id = XS_general_ID[i]
        xs_array += f"xsArraySetInt(class_id_units, {i},{class_id});\n"
    xs_john = f"""
    int john_expedition_manager = {UnitInfo.KING.ID} ;
    float expedition_area_size = 5;
    float expedition_attack_reload = 0.3;
    float expedition_regen_rate = 20;
    float workrate_john = 1.5 ;
    int available_manager = 1;
    int class_id_units = -1;
void setup_aura_blue() {{
    int john_galverb = xsGetWorldPlayerId(1);
    int permaAuraEffects = cAuraEffectBitMultiply ;
    int permaAuraregen = 0;
    xsEffectAmount(cSetAttribute,john_expedition_manager, 0, 150, john_galverb);
    xsEffectAmount(cSetAttribute,john_expedition_manager, cCombatAbility, 32, john_galverb);
    xsEffectAmount(cSetAttribute,john_expedition_manager, {ObjectAttribute.AVAILABLE_UNIT_FLAG}, available_manager, john_galverb);
    xsEffectAmount(cSetAttribute,john_expedition_manager, {ObjectAttribute.DISABLED_UNIT_FLAG}, 4, john_galverb);
    {xs_array}
for (i = 0; < xsArrayGetSize(class_id_units)) {{
    int class_id_value = xsArrayGetInt(class_id_units, i);
    bool expedition_manager_speed = xsAddAura(john_expedition_manager, class_id_value, john_galverb, {ObjectAttribute.ATTACK_RELOAD_TIME}, expedition_attack_reload, expedition_area_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);    
    bool expedition_manager_regen = xsAddAura(john_expedition_manager, class_id_value, john_galverb, {ObjectAttribute.REGENERATION_RATE}, expedition_regen_rate, expedition_area_size, permaAuraregen, cAuraDiplomacyGaiaYouAlly);  
    }}
    bool expedition_manager_workrate = xsAddAura(john_expedition_manager, 904, john_galverb, {ObjectAttribute.WORK_RATE}, workrate_john, expedition_area_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);  


}}
// ===== GANG DE JOHN =====
const int GANG_BANDIT   = {HeroInfo.LITTLE_JOHN.ID};
const int GANG_ASSASSIN = {HeroInfo.SCYTHIAN_WILD_WOMAN.ID};
const int GANG_ARCHER   = {HeroInfo.PRITHVI.ID};
const int GANG_ARMORED  = {HeroInfo.IVAYLO_DISMOUNTED.ID};
const int GANG_CHIEF    = {HeroInfo.LLYWELYN_AP_GRUFFYDD.ID};
const int GANG_SHOTGUN  = {HeroInfo.MUSTAFA_PASHA.ID};
const int GANG_TENT     = {BuildingInfo.TENT_C.ID};
int GANG_MAX      = 4;
const int GANG_TIER_2   = 10;  // conversions pour les archers / bandits en armure
const int GANG_TIER_3   = 25;  // conversions pour les fusils a pompe / chef
const int GANG_TIER_4   = 35 ;
const int GANG_TIER_5   = 55 ;
const int GANG_TIER_6   = 75 ; 
int gang_last_level = 0;

void gang_set_stats(int unit = -1, float hp = 0.0, int atk_class = 4, int atk = 0, int m_armor = 0, int p_armor = 0, float speed = 1.0, float reload = 2.0) {{
    int john_galverb = xsGetWorldPlayerId(1);
    xsEffectAmount(cSetAttribute, unit, {ObjectAttribute.HIT_POINTS}, hp, john_galverb);
    xsEffectAmount(cSetAttribute, unit, cAttack, atk_class * 256 + atk, john_galverb);
    xsEffectAmount(cSetAttribute, unit, cArmor, 4 * 256 + m_armor, john_galverb);
    xsEffectAmount(cSetAttribute, unit, cArmor, 3 * 256 + p_armor, john_galverb);
    xsEffectAmount(cSetAttribute, unit, {ObjectAttribute.MOVEMENT_SPEED}, speed, john_galverb);
    xsEffectAmount(cSetAttribute, unit, {ObjectAttribute.ATTACK_RELOAD_TIME}, reload, john_galverb);
    xsEffectAmount(cSetAttribute, unit, {ObjectAttribute.POPULATION}, 0, john_galverb);
}}

void gang_set_missiles(int unit = -1, int count = 1) {{
    int john_galverb = xsGetWorldPlayerId(1);
    xsEffectAmount(cSetAttribute, unit, {ObjectAttribute.TOTAL_MISSILES}, count, john_galverb);
    xsEffectAmount(cSetAttribute, unit, {ObjectAttribute.MAXIMUM_TOTAL_MISSILES}, count, john_galverb);
}}

void gang_chief_aura(int target = -1) {{
    int john_galverb = xsGetWorldPlayerId(1);
    bool a1 = xsAddAura(GANG_CHIEF, target, john_galverb, cAttack, 2.0, 5.0, 0, cAuraDiplomacyGaiaYouAlly);
    bool a2 = xsAddAura(GANG_CHIEF, target, john_galverb, 116, 1.0, 5.0, 0, cAuraDiplomacyGaiaYouAlly);
    bool a3 = xsAddAura(GANG_CHIEF, target, john_galverb, 117, 1.0, 5.0, 0, cAuraDiplomacyGaiaYouAlly);
}}

void gang_archer_bleed() {{
    int john_galverb = xsGetWorldPlayerId(1);
    int gang_bleed_targets = xsArrayCreateInt(7, 0, "gang_bleed_targets");
    xsArraySetInt(gang_bleed_targets, 0, 900);
    xsArraySetInt(gang_bleed_targets, 1, 936);
    xsArraySetInt(gang_bleed_targets, 2, 944);
    xsArraySetInt(gang_bleed_targets, 3, 912);
    xsArraySetInt(gang_bleed_targets, 4, 947);
    xsArraySetInt(gang_bleed_targets, 5, 923);
    xsArraySetInt(gang_bleed_targets, 6, 906);
    xsEffectAmount(cSetAttribute, GANG_ARCHER, cCombatAbility, 128, john_galverb);
    xsResetTaskAmount();
    xsTaskAmount(cTaskAttrWorkValue1, -360.0);   // 30 PV en 5 s (la regen est en PV/minute)
    xsTaskAmount(cTaskAttrWorkValue2, 5.0);      // duree
    xsTaskAmount(cTaskAttrWorkRange, 1);         // sur la cible
    xsTaskAmount(cTaskAttrSearchWaitTime, 109);  // regeneration
    xsTaskAmount(cTaskAttrCombatLevelFlag, 2);   // ne se cumule pas
    xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);
    xsModifyObjectTasks(GANG_ARCHER, john_galverb);
    for (i = 0; < xsArrayGetSize(gang_bleed_targets)) {{
        xsTaskAmount(cTaskAttrObjectClass, xsArrayGetInt(gang_bleed_targets, i));
        xsModifyObjectTasks(GANG_ARCHER, john_galverb);
    }}
}}

rule john_gang_setup
    active
    minInterval 2
    maxInterval 2
{{
    int john_galverb = xsGetWorldPlayerId(1);
    //             unit           HP     cls atk  m  p  speed  reload
    gang_set_stats(GANG_BANDIT,   25.0,  4,  4,   0, 0, 1.0,   2.0);
    gang_set_stats(GANG_ASSASSIN, 15.0,  4,  40,  0, 0, 1.13,  2.0);
    gang_set_stats(GANG_ARCHER,   45.0,  3,  8,   0, 0, 0.88,  2.0);
    gang_set_stats(GANG_ARMORED,  85.0,  4,  8,   4, 4, 0.94,  2.0);
    gang_set_stats(GANG_CHIEF,    160.0, 4,  9,   0, 0, 1.0,   1.6);
    gang_set_stats(GANG_SHOTGUN,  70.0,  3,  12,  1, 1, 1.0,   3.5);
    gang_archer_bleed();
    gang_set_missiles(GANG_SHOTGUN, 8);
    xsEffectAmount(cSetAttribute, GANG_CHIEF, cCombatAbility, 32, john_galverb);
    gang_chief_aura(GANG_BANDIT);
    gang_chief_aura(GANG_ASSASSIN);
    gang_chief_aura(GANG_ARCHER);
    gang_chief_aura(GANG_ARMORED);
    gang_chief_aura(GANG_SHOTGUN);
    xsDisableSelf();
}}

void john_gang_reinforcement() {{
    int john_galverb = xsGetWorldPlayerId(1);
    if (xsGetObjectCount(john_galverb, GANG_TENT) > 0) {{
        int gang_size = 1 + xsGetObjectCount(john_galverb, john_expedition_manager);
        if (gang_size > GANG_MAX) {{ gang_size = GANG_MAX; }}
        int unit_a = GANG_BANDIT;
        int unit_b = GANG_ASSASSIN;
        int gang_conversions = xsPlayerAttribute(john_galverb, 41);
        if (gang_conversions >= GANG_TIER_2) {{ unit_a = GANG_ARCHER; unit_b = GANG_ARMORED; }}
        if (gang_conversions >= GANG_TIER_3) {{ unit_a = GANG_SHOTGUN; unit_b = GANG_SHOTGUN; }}
        if (gang_conversions >= GANG_TIER_4) {{ GANG_MAX = 6; }}
        if (gang_conversions >= GANG_TIER_5) {{ GANG_MAX = 8; }}
        // two time buff
        if (gang_conversions >= GANG_TIER_6) {{ GANG_MAX = 12;  }}
        int n_b = gang_size / 2;
        int n_a = gang_size - n_b;
        xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1, john_galverb);
        if ((gang_conversions >= GANG_TIER_3) && (xsGetObjectCount(john_galverb, GANG_CHIEF) < 1)) {{
            xsEffectAmount(cSpawnUnit, GANG_CHIEF, GANG_TENT, 1, john_galverb);
            n_a = n_a - 1;
        }}
        if (n_a > 0) {{ xsEffectAmount(cSpawnUnit, unit_a, GANG_TENT, n_a, john_galverb); }}
        if (n_b > 0) {{ xsEffectAmount(cSpawnUnit, unit_b, GANG_TENT, n_b, john_galverb); }}
    }}
}}

void gang_buff(int unit = -1, int atk_class = 4) {{
    int john_galverb = xsGetWorldPlayerId(1);
    xsEffectAmount(cMulAttribute, unit, {ObjectAttribute.HIT_POINTS}, 1.10, john_galverb);
    xsEffectAmount(cAddAttribute, unit, cAttack, atk_class * 256 + 1, john_galverb);
}}

void john_gang_level_buff() {{
    gang_buff(GANG_BANDIT, 4);
    gang_buff(GANG_ASSASSIN, 4);
    gang_buff(GANG_ARCHER, 3);
    gang_buff(GANG_ARMORED, 4);
    gang_buff(GANG_SHOTGUN, 3);
}}

rule john_gang_watch
    active
    minInterval 1
    maxInterval 1
{{
    if (P1_level > gang_last_level) {{
        gang_last_level = gang_last_level + 1;
        if (gang_last_level % 2 == 0) {{ john_gang_reinforcement(); }}
        if (gang_last_level % 5 == 0) {{ john_gang_level_buff(); }}
    }}
}}
rule john_gang_display
    active
    minInterval 1
    maxInterval 1
{{
    int john_galverb = xsGetWorldPlayerId(1);
    float gang_conversion_display = xsPlayerAttribute(john_galverb, 41);
    xsEffectAmount(cSetAttribute, {HeroInfo.ZAKARE.ID}, {ObjectAttribute.STONE_COSTS}, gang_conversion_display, john_galverb);
}}
void dispatch_management(){{
    int john_galverb = xsGetWorldPlayerId(1);
    available_manager = available_manager + 2;
    int permaAuraEffects = cAuraEffectBitMultiply ;
    xsEffectAmount(cSetAttribute,john_expedition_manager, {ObjectAttribute.AVAILABLE_UNIT_FLAG}, available_manager, john_galverb);
}}
void economy_direction() {{
    int john_galverb = xsGetWorldPlayerId(1);
    workrate_john = workrate_john * 1.15;
    int permaAuraEffects = cAuraEffectBitMultiply ;
    bool expedition_manager_workrate = xsAddAura(john_expedition_manager, 904, john_galverb, {ObjectAttribute.WORK_RATE}, workrate_john, expedition_area_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);  

}}
void troop_management() {{
    int john_galverb = xsGetWorldPlayerId(1);
    expedition_attack_reload = expedition_attack_reload * 0.86;
    expedition_regen_rate = expedition_regen_rate * 1.15;
    int permaAuraEffects = cAuraEffectBitMultiply ;
    int permaAuraregen = 0;
    for (i = 0; < xsArrayGetSize(class_id_units)) {{
        int class_id_value = xsArrayGetInt(class_id_units, i);
        bool expedition_manager_speed = xsAddAura(john_expedition_manager, class_id_value, john_galverb, {ObjectAttribute.ATTACK_RELOAD_TIME}, expedition_attack_reload, expedition_area_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);    
        bool expedition_manager_regen = xsAddAura(john_expedition_manager, class_id_value, john_galverb, {ObjectAttribute.REGENERATION_RATE}, expedition_regen_rate, expedition_area_size, permaAuraregen, cAuraDiplomacyGaiaYouAlly);  
        }}
}}
void extend_peremiters() {{
int john_galverb = xsGetWorldPlayerId(1);
expedition_area_size = expedition_area_size + 0.75;
int permaAuraEffects = cAuraEffectBitMultiply ;
int permaAuraregen = 0;
for (i = 0; < xsArrayGetSize(class_id_units)) {{
        int class_id_value = xsArrayGetInt(class_id_units, i);
        bool expedition_manager_speed = xsAddAura(john_expedition_manager, class_id_value, john_galverb, {ObjectAttribute.ATTACK_RELOAD_TIME}, expedition_attack_reload, expedition_area_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);    
        bool expedition_manager_regen = xsAddAura(john_expedition_manager, class_id_value, john_galverb, {ObjectAttribute.REGENERATION_RATE}, expedition_regen_rate, expedition_area_size, permaAuraregen, cAuraDiplomacyGaiaYouAlly);  
        }}
    bool expedition_manager_workrate = xsAddAura(john_expedition_manager, 904, john_galverb, {ObjectAttribute.WORK_RATE}, workrate_john, expedition_area_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);  

}}
    """
    joh_tech_list = [(TechInfo.BLANK_TECHNOLOGY_0.ID, "dispatch_management();"),
                     (TechInfo.BLANK_TECHNOLOGY_1.ID, "economy_direction();"),
                     (TechInfo.BLANK_TECHNOLOGY_2.ID, "troop_management();"),
                     (TechInfo.BLANK_TECHNOLOGY_3.ID, "extend_peremiters();")]
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_john)
    return xs_john


def Gary_buerg_xs(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    XS_general_ID = [900, 936, 944, 906, 912, 947, 955, 913, 923, 906, 912, 947]
    melee_general_ID = [906, 912, 947]
    xs_gary = f"""
int relic_count_check = 0;
int five_relic_check_positive = 5;
int five_relic_check_negative = 0;
int ten_relic_check_positive = 10;
int ten_relic_check_negative = 0;
int cycle_count = 1;
int relic_digged = 1;
int digged_count = 0;
int relic_id = {OtherInfo.RELIC.ID} ;
int tent_c = {BuildingInfo.TENT_C.ID} ;
rule relic_check_count_P2
active
minInterval 1
maxInterval 1
{{
int relic_capture = 7;
int gary_buerg = xsGetWorldPlayerId(2);
int P2_relic = xsPlayerAttribute(gary_buerg, relic_capture);

if (relic_count_check < P2_relic) {{
    XP_value_P2 = XP_value_P2 + 0.50;
    relic_count_check = relic_count_check + 1;
}}
 else if (relic_count_check > P2_relic) {{
    XP_value_P2 = XP_value_P2 - 0.50;
    relic_count_check = relic_count_check - 1;
}}
if (P2_relic >= five_relic_check_positive) {{
    five_relic_check_negative = five_relic_check_positive ; 
    five_relic_check_positive = five_relic_check_positive + 5;
    for (i = 0; < xsArrayGetSize(class_id_units)) {{
    int class_id_value = xsArrayGetInt(class_id_units, i);
    bool check_melee = (class_id_value == 906) || (class_id_value == 912) || (class_id_value == 947) ;
    if (check_melee == true) {{
            xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, 256 * 4 + 1, gary_buerg);
            }}
    else {{
            xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, 256 * 3 + 1, gary_buerg);
    }}
    }}
}}
 else if (five_relic_check_negative > P2_relic) {{
    five_relic_check_positive = five_relic_check_negative;
    five_relic_check_negative = five_relic_check_negative - 5;
    for (y = 0; < xsArrayGetSize(class_id_units)) {{
    int class_id_value_B = xsArrayGetInt(class_id_units, y);
    bool check_melee_B = (class_id_value_B == 906) || (class_id_value_B == 912) || (class_id_value_B == 947) ;
    if (check_melee_B == true) {{
            xsEffectAmount(cAddAttribute,class_id_value_B, {ObjectAttribute.ATTACK}, -256*4 - 1, gary_buerg);
            }}
    else {{
            xsEffectAmount(cAddAttribute,class_id_value_B, {ObjectAttribute.ATTACK}, -256*3 - 1, gary_buerg);
    }}
    }}
}}
}}

// Prix du forage : les triggers (Class_function) lisent gary_price_check() en condition, comme Hamish
int gary_next_price_step = 1;
bool gary_price_check() {{
    if (digged_count >= gary_next_price_step) {{
        gary_next_price_step = gary_next_price_step + 1;
        return (true);
    }}
    return (false);
}}

void drill_reward() {{
    int gary_buerg = xsGetWorldPlayerId(2);
    digged_count = digged_count + 1;
    cycle_count = cycle_count + 1;
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1, gary_buerg);
    xsEffectAmount(cSpawnUnit, relic_id, tent_c, relic_digged, gary_buerg);
    if (cycle_count == 3) {{
        relic_digged = relic_digged + 1 ;
    }}
    else if (cycle_count == 7) {{
        relic_digged = relic_digged + 1 ;
    }}
    else if (cycle_count == 11){{
        relic_digged = 1;
        cycle_count = 1;
    }}
    xsEffectAmount(cAddAttribute,904, {ObjectAttribute.ARMOR}, -256*3 - 2, gary_buerg);
    xsEffectAmount(cAddAttribute,904, {ObjectAttribute.ARMOR}, -256*4 - 1, gary_buerg);
    xsEffectAmount(cAddAttribute,904, {ObjectAttribute.HIT_POINTS}, -15, gary_buerg);
}}
void setup_gary() {{
    int gary_buerg = xsGetWorldPlayerId(2);
    xsEffectAmount(cAddAttribute,{BuildingInfo.MONASTERY.ID}, {ObjectAttribute.GARRISON_CAPACITY}, 5, gary_buerg);
    xsEffectAmount(cAddAttribute,904, {ObjectAttribute.ARMOR}, 256*3 + 2, gary_buerg);
    xsEffectAmount(cAddAttribute,904, {ObjectAttribute.ARMOR}, 256*4 + 1, gary_buerg);
    xsEffectAmount(cAddAttribute,904, {ObjectAttribute.HIT_POINTS}, 15, gary_buerg);
}}

    """
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_gary)
    return xs_gary


MARKUS_PRICES = [100, 130, 169, 220, 286, 371, 483, 627, 816, 1060, 1379, 1792]


def Markus_skioliose_XS(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_function = f"""
int tech_selection = 0;
void setup_markus() {{
    int markus_skoliose = xsGetWorldPlayerId(3);
    xsEffectAmount(cSetAttribute,{HeroInfo.SABOTEUR.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 0, markus_skoliose);
}}
void outpost_aura_markus() {{
    const int cOutpost_id = {BuildingInfo.OUTPOST.ID} ;
    int markus = xsGetWorldPlayerId(3);
    float bleed_value = -60000.0; /* HP/min */
    float bleed_range = 5.0;
    int auraEffects = cAuraEffectBitRangeIndicator + cAuraEffectBitAdvancedRangeIndicator;
    bool aura1Added = xsAddAura(cOutpost_id, cOutpost_id, markus, cRegenerationRate, bleed_value, bleed_range, auraEffects, cAuraDiplomacyYou);
}}
//
int outpost_count = 0;
int b_one = 0;
int b_two = 0;
int b_three = 0;
int b_four = 0;
int b_five = 0;
int b_six = 0;
int b_seven = 0;
int b_eight = 0;
int b_nine = 0;
int b_ten = 0;
int b_eleven = 0;
int b_twelve = 0;
int b_thirsty = 0;
int b_fourty = 0;
int b_fifty = 0;
int bomb_number = 1;
float markus_workrate_bonus_a = 1.15 ;

float price_reduction = 0.90;
rule outpost_check_count_P3
active
minInterval 1
maxInterval 1
{{
int markus = xsGetWorldPlayerId(3);
int current_outpost = xsGetObjectCount(markus,{BuildingInfo.OUTPOST.ID});
int class_id_value = 0;
bool check_melee = false;
if (current_outpost > outpost_count) {{
    outpost_count = outpost_count + 1;
}}
 else if (current_outpost < outpost_count) {{
    outpost_count = outpost_count - 1;
}}
if ((outpost_count >= 3) && (b_one == 0))
{{
    b_one = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[0]});
    for (i = 0; < xsArrayGetSize(class_id_units)) 
    {{
    class_id_value = xsArrayGetInt(class_id_units, i);
    check_melee = (class_id_value == 906) || (class_id_value == 912) || (class_id_value == 947) ;
        if (check_melee == true) {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, 256 * 4 + 1, markus);
                }}
        else {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, 256 * 3 + 1, markus);

        }}
    }}
}}
else if ((outpost_count < 3) && (b_one == 1)) {{
b_one = 0;
xsSetPlayerAttribute(markus, 498, 0);
for (i = 0; < xsArrayGetSize(class_id_units)) 
    {{
    class_id_value = xsArrayGetInt(class_id_units, i);
    check_melee = (class_id_value == 906) || (class_id_value == 912) || (class_id_value == 947) ;
        if (check_melee == true) {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, -256*4 - 1, markus);
                }}
        else {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, -256*3 - 1, markus);
        }}
    }}
}}


if ((outpost_count >= 7) && (b_two == 0))
{{
    b_two = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[1]});
    xsEffectAmount(cMulAttribute,904, {ObjectAttribute.WORK_RATE}, markus_workrate_bonus_a, markus);
}}
else if ((outpost_count < 7) && (b_two == 1))
{{
    b_two = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[0]});
    xsEffectAmount(cMulAttribute,904, {ObjectAttribute.WORK_RATE}, 1.0 / markus_workrate_bonus_a, markus);
}}

if ((outpost_count >= 12) && (b_three == 0))
{{
    b_three = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[2]});
    xsEffectAmount(cMulAttribute,903, 104, price_reduction, markus);
    xsEffectAmount(cMulAttribute,903, 106, price_reduction, markus);
    xsEffectAmount(cMulAttribute,952, 104, price_reduction, markus);
    xsEffectAmount(cMulAttribute,952, 106, price_reduction, markus);

}}
else if ((outpost_count < 12) && (b_three == 1))
{{
    b_three = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[1]});
    xsEffectAmount(cMulAttribute,903, 104, 1.0 / price_reduction, markus);
    xsEffectAmount(cMulAttribute,903, 106, 1.0 / price_reduction, markus);
    xsEffectAmount(cMulAttribute,952, 104, 1.0 / price_reduction, markus);
    xsEffectAmount(cMulAttribute,952, 106, 1.0 / price_reduction, markus);
    xsEffectAmount(cAddAttribute,903, 104, -1, markus);
    xsEffectAmount(cAddAttribute,903, 106, -1, markus);
    xsEffectAmount(cAddAttribute,952, 104, -1, markus);
    xsEffectAmount(cAddAttribute,952, 106, -1, markus);
}}
//-------------------******-------------------------------------------
if ((outpost_count >= 25) && (b_four == 0))
{{
    b_four = 1;
    xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, 256*3+3, markus);
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[3]});
}}
else if ((outpost_count < 25) && (b_four == 1))
{{
    b_four = 0;
    xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, -256*3-3, markus);
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[2]});
}}
//-------------------******-------------------------------------------

//-------------------******-------------------------------------------
if ((outpost_count >= 45) && (b_five == 0))
{{
    b_five = 1;
    xsEffectAmount(cAddAttribute,{BuildingInfo.CASTLE.ID}, {ObjectAttribute.ATTACK}, 256*3+2, markus);
    xsEffectAmount(cAddAttribute,{BuildingInfo.CASTLE.ID}, {ObjectAttribute.MAXIMUM_TOTAL_MISSILES}, 2, markus);
    xsEffectAmount(cAddAttribute,{BuildingInfo.CASTLE.ID}, {ObjectAttribute.TOTAL_MISSILES}, 2, markus);
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[4]});

}}
else if ((outpost_count < 45) && (b_five == 1))
{{
    b_five = 0;
    xsEffectAmount(cAddAttribute,{BuildingInfo.CASTLE.ID}, {ObjectAttribute.ATTACK}, -256*3-2, markus);
    xsEffectAmount(cAddAttribute,{BuildingInfo.CASTLE.ID}, {ObjectAttribute.MAXIMUM_TOTAL_MISSILES}, -2, markus);
    xsEffectAmount(cAddAttribute,{BuildingInfo.CASTLE.ID}, {ObjectAttribute.TOTAL_MISSILES}, -2, markus);
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[3]});
}}
//-------------------******-------------------------------------------

if ((outpost_count >= 65) && (b_six == 0))
{{
    b_six = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[5]});
    for (i = 0; < xsArrayGetSize(class_id_units))  
    {{
        class_id_value = xsArrayGetInt(class_id_units, i);
        xsEffectAmount(cMulAttribute,class_id_value, {ObjectAttribute.HIT_POINTS}, 1.20, markus);
    }}

}}
else if ((outpost_count < 65) && (b_six == 1))
{{
    b_six = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[4]});
    for (i = 0; < xsArrayGetSize(class_id_units))  
    {{
        class_id_value = xsArrayGetInt(class_id_units, i);
        xsEffectAmount(cMulAttribute,class_id_value, {ObjectAttribute.HIT_POINTS}, 1.0 / 1.20 , markus);
    }}
}}
//-------------------******-------------------------------------------

//-------------------******-------------------------------------------
if ((outpost_count >= 85) && (b_seven == 0))
{{
    b_seven = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[6]});
    xsEffectAmount(cMulAttribute,919, {ObjectAttribute.WORK_RATE}, 1.15, markus);

}}
else if ((outpost_count < 85) && (b_seven == 1))
{{
    b_seven = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[5]});
    xsEffectAmount(cMulAttribute,919, {ObjectAttribute.WORK_RATE}, 1.0 / 1.15, markus);
}}
//-------------------******-------------------------------------------

//-------------------******-------------------------------------------
if ((outpost_count >= 125) && (b_eight == 0)) //come back here
{{
    b_eight = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[7]});
    xsEnableRule("markus_bomb");

}}
else if ((outpost_count < 125) && (b_eight == 1))
{{
    b_eight = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[6]});
    xsDisableRule("markus_bomb");
}}
//-------------------******-------------------------------------------
//-------------------******-------------------------------------------
if ((outpost_count >= 145) && (b_nine == 0))
{{
    b_nine = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[8]});
    xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, 256*3 + 8, markus);
    xsEffectAmount(cAddAttribute,906, {ObjectAttribute.ATTACK}, 256*4 + 3, markus);
    xsEffectAmount(cAddAttribute,912, {ObjectAttribute.ATTACK}, 256*4 + 3, markus);
    xsEffectAmount(cSetAttribute,906, {ObjectAttribute.BLAST_WIDTH}, 1.0, markus);
    xsEffectAmount(cSetAttribute,912, {ObjectAttribute.BLAST_WIDTH},  1.0, markus);
    xsEffectAmount(cSetAttribute,906, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 4, markus);
    xsEffectAmount(cSetAttribute,912, {ObjectAttribute.BLAST_ATTACK_LEVEL},  4, markus);

}}
else if ((outpost_count < 145) && (b_nine == 1))
{{
    b_nine = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[7]});
    xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, -256*3 - 8, markus);
    xsEffectAmount(cAddAttribute,906, {ObjectAttribute.ATTACK}, -256*4 - 3, markus);
    xsEffectAmount(cAddAttribute,912, {ObjectAttribute.ATTACK}, -256*4 - 3, markus);
    xsEffectAmount(cSetAttribute,906, {ObjectAttribute.BLAST_WIDTH}, 0.0, markus);
    xsEffectAmount(cSetAttribute,912, {ObjectAttribute.BLAST_WIDTH},  0.0, markus);
}}
//-------------------******-------------------------------------------
//-------------------******-------------------------------------------
if ((outpost_count >= 175) && (b_ten == 0))
{{
    b_ten = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[9]});
    xsEffectAmount(cMulAttribute,904, {ObjectAttribute.WORK_RATE}, markus_workrate_bonus_a, markus);
    xsEffectAmount(cMulAttribute,919, {ObjectAttribute.WORK_RATE}, 1.15, markus);
    xsEffectAmount(cMulAttribute,903, {ObjectAttribute.HIT_POINTS}, 1.15, markus);
    xsEffectAmount(cMulAttribute,952, {ObjectAttribute.HIT_POINTS}, 1.15, markus);

}}
else if ((outpost_count < 175) && (b_ten == 1))
{{
    b_ten = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[8]});
    xsEffectAmount(cMulAttribute,904, {ObjectAttribute.WORK_RATE}, 1.0 / markus_workrate_bonus_a, markus);
    xsEffectAmount(cMulAttribute,919, {ObjectAttribute.WORK_RATE}, 1.0 / 1.15, markus);
    xsEffectAmount(cMulAttribute,903, {ObjectAttribute.HIT_POINTS}, 1.0 / 1.15, markus);
    xsEffectAmount(cMulAttribute,952, {ObjectAttribute.HIT_POINTS}, 1.0 / 1.15, markus);
}}
//-------------------******-------------------------------------------

//-------------------******-------------------------------------------
if ((outpost_count >= 225) && (b_eleven == 0))
{{
    b_eleven = 1;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[10]});
    bomb_number = 5;

}}
else if ((outpost_count < 225) && (b_eleven == 1))
{{
    b_eleven = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[9]});
    bomb_number = 1;
}}
//-------------------******-------------------------------------------
//-------------------******-------------------------------------------
if ((outpost_count >= 300) && (b_twelve == 0))
{{
    b_twelve = 1;
    xsEffectAmount(cMulAttribute,904, {ObjectAttribute.WORK_RATE}, markus_workrate_bonus_a, markus);
    xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, 256*3+12, markus);
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[11]});
    for (i = 0; < xsArrayGetSize(class_id_units)) 
    {{
    class_id_value = xsArrayGetInt(class_id_units, i);
    check_melee = (class_id_value == 906) || (class_id_value == 912) || (class_id_value == 947) ;
        if (check_melee == true) {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, 256*4 + 20, markus);
                }}
        else {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, 256*3 + 20, markus);
        }}
    }}

}}
else if ((outpost_count < 300) && (b_twelve == 1))
{{
    b_twelve = 0;
    xsSetPlayerAttribute(markus, 498, {MARKUS_PRICES[10]});
    xsEffectAmount(cMulAttribute,904, {ObjectAttribute.WORK_RATE}, 1.0 / markus_workrate_bonus_a, markus);
    xsEffectAmount(cAddAttribute,952, {ObjectAttribute.ATTACK}, -256*3-12, markus);
    for (i = 0; < xsArrayGetSize(class_id_units)) 
    {{
    class_id_value = xsArrayGetInt(class_id_units, i);
    check_melee = (class_id_value == 906) || (class_id_value == 912) || (class_id_value == 947) ;
        if (check_melee == true) {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, -256*4 - 20, markus);
                }}
        else {{
                xsEffectAmount(cAddAttribute,class_id_value, {ObjectAttribute.ATTACK}, -256*3 - 20, markus);
        }}
    }}
}}
//-------------------******-------------------------------------------
}}

rule markus_bomb
inactive
minInterval 1200
maxInterval 1200
{{
    int markus = xsGetWorldPlayerId(3);
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1, markus);
    xsEffectAmount(cSpawnUnit, {HeroInfo.SABOTEUR.ID}, {BuildingInfo.TENT_C.ID}, bomb_number, markus);
}}
"""
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_function)
    return xs_function


def Morange_legellan_xs(scenario, trigger_manager):
    merc_list = [HeroInfo.CUSI_YUPANQUI.ID, HeroInfo.PACAL_II.ID, HeroInfo.CUNHAMBEBE.ID,
                 HeroInfo.FRANKISH_PALADIN.ID, HeroInfo.LA_HIRE.ID, HeroInfo.CHARLEMAGNE.ID,
                 HeroInfo.JAYAVIRAVARMAN.ID, HeroInfo.GAJAH_MADA.ID, HeroInfo.DAGNAJAN.ID, HeroInfo.RAJENDRA_CHOLA.ID,
                 HeroInfo.JEAN_BUREAU.ID, HeroInfo.GUGLIELMO_EMBRIACO.ID, HeroInfo.FRANCESCO_SFORZA.ID]
    stat_list = [(50, "256*4 + 5", "256 * 4 + 3", "256 * 3 + 1"), (45, "256*3 + 4", "256 * 4 + 1", "256 * 3 + 1"),
                 (45, "256*4 + 8", "256 * 4 + 0", "256 * 3 + 0"),
                 (125, "256*4 + 10", "256 * 4 + 4", "256 * 3 + 2"), (65, "256*3 + 8", "256 * 4 + 1", "256 * 3 + 6"),
                 (70, "256*4 + 6", "256 * 4 + 1", "256 * 3 + 1"),
                 (80, "256*4 + 9", "256 * 4 + 3", "256 * 3 + 3"), (125, "256*3 + 8", "256 * 4 + 1", "256 * 3 + 1"),
                 (320, "256*3 + 10", "256 * 4 + 1", "256 * 3 + 1"), (95, "256*4 + 8", "256 * 4 + 0", "256 * 3 + 3"),
                 (80, "256*4 + 45", "256 * 4 + 0", "256 * 3 + 15"), (100, "256*3 + 15", "256 * 4 + 3", "256 * 3 + 3"),
                 (95, "256*4 + 11", "256 * 4 + 4", "256 * 3 + 3"),
                 ]
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_function = f"""
int mercenarie_array = -1;
int morrange = -1;
void setup_morrange(){{
morrange = xsGetWorldPlayerId(4);
xsEffectAmount(cSetAttribute,{HeroInfo.ZHOU_YU.ID},{ObjectAttribute.TRAIN_TIME} , 15, morrange);
xsEffectAmount(cSetAttribute,{HeroInfo.ZHAO_YUN.ID},{ObjectAttribute.TRAIN_TIME} , 45, morrange);
xsEffectAmount(cSetAttribute,{HeroInfo.ZHANG_FEI.ID},{ObjectAttribute.TRAIN_TIME} , 30, morrange);
xsEffectAmount(cSetAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.TRAIN_TIME} , 45, morrange);
xsEffectAmount(cSetAttribute,{BuildingInfo.TRADE_WORKSHOP.ID},{ObjectAttribute.WORK_RATE} , 100, morrange);
"""
    merc_size = len(merc_list)
    xs_function += f"""
mercenarie_array = xsArrayCreateInt(11, {merc_size}, "mercenarie_array");
"""
    for mercenaries in range(len(merc_list)):
        unit_id = merc_list[mercenaries]
        xs_function += f"""
xsArraySetInt(mercenarie_array, {mercenaries}, {unit_id});
"""
    for mercenaries in range(len(merc_list)):
        unit_id = merc_list[mercenaries]
        hp, atk, armor, piercing = stat_list[mercenaries]
        xs_function += f"""
xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.HIT_POINTS}, {hp}, morrange);
xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.ATTACK}, {atk}, morrange);
xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.ARMOR}, {armor}, morrange);
xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.ARMOR}, {piercing}, morrange);
xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.DEAD_UNIT_ID}, {UnitInfo.INVISIBLE_OBJECT_A.ID}, morrange);
"""
        if unit_id == HeroInfo.CHARLEMAGNE.ID:
            xs_function += f"""
xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.COMBAT_ABILITY}, 4, morrange);
            """
        elif unit_id == HeroInfo.RAJENDRA_CHOLA.ID:
            xs_function += f"""
            xsEffectAmount(cSetAttribute,{unit_id}, {ObjectAttribute.MOVEMENT_SPEED}, 6, morrange);
                        """
    xs_function += f"""

"""
    xs_function += "}"

    xs_function += f"""
void toulouse_sword(){{
for (i = 0; < xsArrayGetSize(mercenarie_array))
    {{
        int merc_id = xsArrayGetInt(mercenarie_array, i);
        bool check_melee = (merc_id == {HeroInfo.CHARLEMAGNE.ID}) || (merc_id == {HeroInfo.DAGNAJAN.ID}) || (merc_id == {HeroInfo.PACAL_II.ID}) || (merc_id == {HeroInfo.GUGLIELMO_EMBRIACO.ID}) || (merc_id == {HeroInfo.JEAN_BUREAU.ID}); 
        if (check_melee != true){{
            xsEffectAmount(cAddAttribute,merc_id, cAttack, 256*4 + 2, morrange);
        }}
    }}
}}
void armor_from_poitier(){{
    for (i = 0; < xsArrayGetSize(mercenarie_array))
    {{
        int merc_id = xsArrayGetInt(mercenarie_array, i);
        xsEffectAmount(cAddAttribute,merc_id, cArmor, 256*4 + 2, morrange);
        xsEffectAmount(cAddAttribute,merc_id, cArmor, 256*3 + 2, morrange);

    }}
}}
void projectile_from_brezt(){{
    for (i = 0; < xsArrayGetSize(mercenarie_array))
    {{
        int merc_id = xsArrayGetInt(mercenarie_array, i);
        bool check_melee = (merc_id == {HeroInfo.CHARLEMAGNE.ID}) || (merc_id == {HeroInfo.DAGNAJAN.ID}) || (merc_id == {HeroInfo.PACAL_II.ID}) || (merc_id == {HeroInfo.GUGLIELMO_EMBRIACO.ID}) || (merc_id == {HeroInfo.JEAN_BUREAU.ID}); 
        if (check_melee == true){{
            xsEffectAmount(cAddAttribute,merc_id, cAttack, 256*4 + 2, morrange);
            xsEffectAmount(cAddAttribute,merc_id, cAttack, 256*3 + 2, morrange);
        }}   
    }}
}}
int dead_merc = 0;
int dead_count_reached = 0;
int brought_merc = 0;
int brought_merc_limit = 35;
int dead_marc_limit = 45;
float inflation = 1.0;
float inflation_east_merc = 1.0;
// Prix de base des mercenaires (le XS impose ces prix des le debut)
const int BASE_PRICE_LOCAL = 150;
const int BASE_PRICE_FRENCH = 500;
const int BASE_PRICE_EAST = 900;
const int BASE_PRICE_ITALIAN = 1050;
const int MERC_PRICE_MAX = 5000;
float charisma_discount = 1.0;
int price_french = 500;
int price_local = 150;
int price_italian = 1050;
int price_east = 900;

// prix = base x inflation x reduction de French charisma, plafonne a 5000
int merc_price(int base = 0, float merc_inflation = 1.0) {{
    float f = base;
    f = f * merc_inflation;
    f = f * charisma_discount;
    int p = f;
    if (p > MERC_PRICE_MAX) {{
        p = MERC_PRICE_MAX;
    }}
    if (p < 1) {{
        p = 1;
    }}
    return (p);
}}

void update_merc_prices() {{
    price_local = merc_price(BASE_PRICE_LOCAL, inflation);
    price_french = merc_price(BASE_PRICE_FRENCH, inflation);
    price_italian = merc_price(BASE_PRICE_ITALIAN, inflation);
    price_east = merc_price(BASE_PRICE_EAST, inflation_east_merc);
    xsEffectAmount(cSetAttribute,{HeroInfo.ZHOU_YU.ID},{ObjectAttribute.GOLD_COSTS} , price_local, morrange);
    xsEffectAmount(cSetAttribute,{HeroInfo.ZHAO_YUN.ID},{ObjectAttribute.GOLD_COSTS} , price_french, morrange);
    xsEffectAmount(cSetAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.GOLD_COSTS} , price_east, morrange);
    xsEffectAmount(cSetAttribute,{HeroInfo.ZHANG_FEI.ID},{ObjectAttribute.GOLD_COSTS} , price_italian, morrange);
}}

// Impose les prix de base au debut de la partie
rule merc_price_setup
    active
    minInterval 2
    maxInterval 2
    {{
    morrange = xsGetWorldPlayerId(4);
    update_merc_prices();
    xsDisableSelf();
    }}

void french_charisma(){{
    charisma_discount = charisma_discount * 0.90;
    if (inflation >= 1.20) {{
        inflation = inflation - 0.20;
    }}
    if (inflation_east_merc >= 1.20) {{
        inflation_east_merc = inflation_east_merc - 0.20;
    }}
    update_merc_prices();
}}

rule inflation_mercenaries
    active
    minInterval 15
    maxInterval 15
    {{
    bool inflation_changed = false;
    if (dead_merc >= dead_marc_limit) {{
        inflation = inflation + 0.15;
        dead_merc = 0;
        dead_count_reached = dead_count_reached +1;
        bool lost_lot = (dead_count_reached >= 15) && (danger_level >= 80);
            if (danger_level >= 160) {{
                dead_marc_limit = dead_marc_limit - 5;
            }}
            else if (danger_level >= 120) {{
                dead_marc_limit = dead_marc_limit - 10;
            }}
            else if (danger_level >= 80) {{
                dead_marc_limit = dead_marc_limit - 10;
            }}
            else if (danger_level >= 40) {{
                dead_marc_limit = dead_marc_limit - 5;
            }}

            if (lost_lot == true) {{
                dead_marc_limit = dead_marc_limit - 5;
            }}
            if (dead_marc_limit < 10) {{
                dead_marc_limit = 10;
            }}
        inflation_changed = true;
    }}
    if (brought_merc >= brought_merc_limit) {{
        inflation = inflation + 0.10;
        inflation_east_merc = inflation_east_merc + 0.30;
        brought_merc = 0;
        inflation_changed = true;
    }}
    if (inflation_changed == true) {{
        update_merc_prices();
    }}
    }}
void local_merc(){{
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1);
    xsEffectAmount(cSpawnUnit, {HeroInfo.CUSI_YUPANQUI.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 2, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.PACAL_II.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 3, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.CUNHAMBEBE.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 4, morrange);
    brought_merc = brought_merc + 1;
}}
void french_merc(){{
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1);
    xsEffectAmount(cSpawnUnit, {HeroInfo.FRANKISH_PALADIN.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 3, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.CHARLEMAGNE.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 3, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.LA_HIRE.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 4, morrange);
    brought_merc = brought_merc + 1;
}}
void east_merc(){{
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1);
    xsEffectAmount(cSpawnUnit, {HeroInfo.DAGNAJAN.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 2, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.GAJAH_MADA.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 2, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.JAYAVIRAVARMAN.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 6, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.RAJENDRA_CHOLA.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 2, morrange);
    brought_merc = brought_merc + 1;
}}
void italian_merc(){{
    xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1);
    xsEffectAmount(cSpawnUnit, {HeroInfo.FRANCESCO_SFORZA.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 5, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.GUGLIELMO_EMBRIACO.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 5, morrange);
    xsEffectAmount(cSpawnUnit, {HeroInfo.JEAN_BUREAU.ID}, {BuildingInfo.TRADE_WORKSHOP.ID}, 1, morrange);
    brought_merc = brought_merc + 1;

}}
void dead_merc_count() {{

    dead_merc = dead_merc + 1;

}}
    """

    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_function)
    return xs_function



# A coller dans XS.py a la place de l'ancienne hamish_davelton_xs
# (les imports BuildingInfo, HeroInfo, OtherInfo, ObjectAttribute, PlayerId sont deja dans XS.py)



def hamish_davelton_xs(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"

    xs_hamish = f"""
int hamish_davelton = -1;
int deer_statut = {BuildingInfo.ARMY_TENT_C.ID} ;
int deer_statut_base_cost = 200; // prix de base de la statue, remis a chaque quete
int low_deer_value = 5;
int quest_done = -1;
int medium_deer_value = 10;
int high_deer_value = 15;
int very_high_deer_value = 25;
int gold_mine_bonus = {HeroInfo.ATAULF.ID} ;
int tree_res_bonus = {HeroInfo.ALGIRDAS.ID} ;
int food_bonus = {HeroInfo.ARISTIDES.ID} ;
int count_gold_mine_bonus = 0 ;
int count_tree_res_bonus = 0 ;
int count_food_bonus = 0 ;
int Hamish_kill = -1;
float villager_workrate = 0.0;

// Bonus de vitesse de travail ajoutes aux villageois selon le palier (a equilibrer)
float workrate_very_high = 0.30;
float workrate_high = 0.20;
float workrate_medium = 0.15;
float workrate_low = 0.10;

// ---------------------------------------------------------------- Compteur de techs
// Toutes les techs Hamish comptent. Les triggers de prix (Class_function) lisent
// hamish_price_check() en condition, comme gaia_buff_check().
int hamish_tech_count = 0;
int hamish_next_price_step = 3;
bool hamish_price_check() {{
    if (hamish_tech_count >= hamish_next_price_step) {{
        hamish_next_price_step = hamish_next_price_step + 3;
        return (true);
    }}
    return (false);
}}

void setup_hamish () {{
    hamish_davelton = xsGetWorldPlayerId(5);
    int permaAuraEffects = cAuraEffectBitMultiply ;
    xsEffectAmount(cSetAttribute,food_bonus, cHitpoints, 1, hamish_davelton);
    xsEffectAmount(cSetAttribute,tree_res_bonus, cHitpoints, 1, hamish_davelton);
    xsEffectAmount(cSetAttribute,gold_mine_bonus, cHitpoints, 1, hamish_davelton);

    xsEffectAmount(cSetAttribute,deer_statut, {ObjectAttribute.STANDING_GRAPHIC}, 764, hamish_davelton);
    xsEffectAmount(cSetAttribute,deer_statut, {ObjectAttribute.STANDING_GRAPHIC_2}, 763, hamish_davelton);

    xsEffectAmount(cSetAttribute,gold_mine_bonus, {ObjectAttribute.DEAD_UNIT_ID}, {OtherInfo.GOLD_MINE.ID}, {PlayerId.GAIA});
    xsEffectAmount(cSetAttribute,tree_res_bonus, {ObjectAttribute.DEAD_UNIT_ID}, {OtherInfo.TREE_C.ID}, {PlayerId.GAIA});
    xsEffectAmount(cSetAttribute,food_bonus, {ObjectAttribute.DEAD_UNIT_ID}, {OtherInfo.FORAGE_BUSH.ID}, {PlayerId.GAIA});
    xsEffectAmount(cSetAttribute,gold_mine_bonus, {ObjectAttribute.DEAD_UNIT_ID}, {OtherInfo.GOLD_MINE.ID}, hamish_davelton);
    xsEffectAmount(cSetAttribute,tree_res_bonus, {ObjectAttribute.DEAD_UNIT_ID}, {OtherInfo.TREE_C.ID}, hamish_davelton);
    // CORRIGE : etait GOLD_MINE
    xsEffectAmount(cSetAttribute,food_bonus, {ObjectAttribute.DEAD_UNIT_ID}, {OtherInfo.FORAGE_BUSH.ID}, hamish_davelton);
    // CORRIGE : le shrine porte l'aura, les villageois (classe 904) la recoivent
    bool hamish_villager_workrate_temple = xsAddAura({BuildingInfo.SHRINE.ID}, 904, hamish_davelton, {ObjectAttribute.WORK_RATE}, 1.4, 4.0, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);
}}


void count_deer_status() {{
    xsDisableRule("inflation_deer_status");
    int deer_statut_count = xsGetObjectCountTotal(hamish_davelton, deer_statut) ;
    if (quest_done > 1) {{
        low_deer_value = 5 * quest_done;
        medium_deer_value = 10 * quest_done;
        high_deer_value = 15 * quest_done;
        very_high_deer_value = 25 * quest_done;
    }}
    // CORRIGE : remise a zero, plus de valeur de la quete precedente
    villager_workrate = 0.0;
    count_gold_mine_bonus = 0;
    count_tree_res_bonus = 0;
    count_food_bonus = 0;

    // les divisions int / float donnent un int (bug XS), voulu ici : nb de statues converties
    if (deer_statut_count >= very_high_deer_value) {{
        villager_workrate = workrate_very_high;
        count_gold_mine_bonus = deer_statut_count / 4 ;
        count_tree_res_bonus = deer_statut_count / 1.5 ;
        count_food_bonus = deer_statut_count / 1.2 ;
        xsSendChat("<AQUA>Os ydych chi'n anrhydeddu natur, bydd yn arwain eich enaid, You have learned well Hamish", hamish_davelton, false) ;
    }} else if (deer_statut_count >= high_deer_value) {{
        villager_workrate = workrate_high;
        count_gold_mine_bonus = deer_statut_count / 5 ;
        count_tree_res_bonus = deer_statut_count / 2 ;
        count_food_bonus = deer_statut_count / 1.5 ;
    }} else if (deer_statut_count >= medium_deer_value) {{
        villager_workrate = workrate_medium;
        count_tree_res_bonus = deer_statut_count / 2 ;
        count_food_bonus = deer_statut_count / 1.5 ;
    }} else if (deer_statut_count >= low_deer_value) {{
        villager_workrate = workrate_low;
        count_tree_res_bonus = deer_statut_count / 2.5 ;
        count_food_bonus = deer_statut_count / 2 ;
    }} else {{
        // CORRIGE : plus de division par deer_statut_count (division par 0 possible)
        xsSendChat("<AQUA>...", hamish_davelton, false) ;
    }}

    // CORRIGE : spawn seulement si > 0, et limite au joueur 5
    if (count_gold_mine_bonus > 0) {{
        xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, count_gold_mine_bonus, hamish_davelton);
        xsEffectAmount(cSpawnUnit, gold_mine_bonus, deer_statut, 1, hamish_davelton);
    }}
    if (count_tree_res_bonus > 0) {{
        xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, count_tree_res_bonus, hamish_davelton);
        xsEffectAmount(cSpawnUnit, tree_res_bonus, deer_statut, 1, hamish_davelton);
    }}
    if (count_food_bonus > 0) {{
        xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, count_food_bonus, hamish_davelton);
        xsEffectAmount(cSpawnUnit, food_bonus, deer_statut, 1, hamish_davelton);
    }}
    if (villager_workrate > 0.0) {{
        xsEffectAmount(cAddAttribute, 904, cWorkRate, villager_workrate, hamish_davelton);
    }}
    quest_done = quest_done + 1;
}}

int increase_limit = -1;
int first_limit = 100;
int second_limit = 200;
int third_limit = 300;
int fourth_limit= 450;
int fifth_limit = 650;
int atk_range = -1;
int atk_melee = -1;
void hamish_limit_calcul() {{
    hamish_tech_count++;
    Hamish_kill = xsPlayerAttribute(hamish_davelton, kill_res);
    increase_limit = 10 * quest_done;
    if (quest_done < 1) {{
        first_limit = Hamish_kill + 50;
        second_limit = Hamish_kill + 80;
        third_limit = Hamish_kill + 110;
        fourth_limit= Hamish_kill + 140;
        fifth_limit = Hamish_kill + 200;
    }}
    else {{
        first_limit = Hamish_kill + 100 + increase_limit;
        // CORRIGE : etait identique a first_limit
        second_limit = Hamish_kill + 140 + increase_limit;
        third_limit = Hamish_kill + 180 + increase_limit;
        fourth_limit= Hamish_kill + 220 + increase_limit;
        fifth_limit = Hamish_kill + 260 + increase_limit;
    }}
}}
void kill_count_hamish () {{
    Hamish_kill = xsPlayerAttribute(hamish_davelton, kill_res);
    if (Hamish_kill >= fifth_limit) {{
        atk_range = 256 * 3 + 7;
        atk_melee = 256 * 4 + 7;
        xsSendChat("<AQUA>From my forge to you ! Your ancestor would be proud of the warrior you become !", hamish_davelton, false) ;
    }} else if (Hamish_kill >= fourth_limit) {{
        atk_range = 256 * 3 + 6;
        atk_melee = 256 * 4 + 6;
    }} else if (Hamish_kill >= third_limit) {{
        atk_range = 256 * 3 + 4;
        atk_melee = 256 * 4 + 4;
    }} else if (Hamish_kill >= second_limit) {{
        atk_range = 256 * 3 + 3;
        atk_melee = 256 * 4 + 3;
    }} else if (Hamish_kill >= first_limit) {{
        atk_range = 256 * 3 + 1;
        atk_melee = 256 * 4 + 1;
    }} else {{
        atk_range = 256 * 3 + 0;
        atk_melee = 256 * 4 + 0;
        xsSendChat("<AQUA>You are not worthy of my fire yet...", hamish_davelton, false) ;
    }}
    xsEffectAmount(cAddAttribute,900, cAttack, atk_range, hamish_davelton);
    xsEffectAmount(cAddAttribute,936, cAttack, atk_range, hamish_davelton);
    xsEffectAmount(cAddAttribute,944, cAttack, atk_range, hamish_davelton);
    xsEffectAmount(cAddAttribute,923, cAttack, atk_range, hamish_davelton);

    xsEffectAmount(cAddAttribute,906, cAttack, atk_melee, hamish_davelton);
    xsEffectAmount(cAddAttribute,912, cAttack, atk_melee, hamish_davelton);
}}

int deer_statut_count_rule = -1;
int price_increase = 5;
rule inflation_deer_status
inactive
minInterval 1
maxInterval 1
{{
    deer_statut_count_rule = xsGetObjectCountTotal(hamish_davelton, deer_statut) ;
    if (deer_statut_count_rule >= price_increase) {{
        xsEffectAmount(cMulAttribute,{BuildingInfo.ARMY_TENT_C.ID},{ObjectAttribute.WOOD_COSTS} , 1.20, hamish_davelton);
        price_increase = price_increase + 3;
    }}
}}

int second_count = -1;
rule ceremonie_bridgid
inactive
minInterval 1
maxInterval 1
{{
    second_count = second_count + 1;
}}
void ceremonie_reward() {{
    xsDisableRule("ceremonie_bridgid");
    if (second_count <= 120)
    {{
        quest_done = 0;
        P5_level = P5_level + 1;
        XP_value_P5 = XP_value_P5 + 0.5;
        xsSendChat("<AQUA> Your ceremony honors me Hamish, use those wisely", hamish_davelton, false) ;
        xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1, hamish_davelton);
        xsEffectAmount(cSpawnUnit, {HeroInfo.AETHELFRITH.ID}, {BuildingInfo.SHRINE.ID}, 5, hamish_davelton);
        xsEffectAmount(cSpawnUnit, {OtherInfo.RELIC.ID}, {BuildingInfo.SHRINE.ID}, 1, hamish_davelton);
    }}
    else if (second_count <= 300) {{
        if (quest_done > 1){{
            quest_done = quest_done - 2;
        }}
        XP_value_P5 = XP_value_P5 + 0.2;
        xsEffectAmount(cModResource, cAttributeSpawnCap, cAttributeSet, 1, hamish_davelton);
        xsEffectAmount(cSpawnUnit, {OtherInfo.RELIC.ID}, {BuildingInfo.SHRINE.ID}, 1, hamish_davelton);
    }}
    else if (second_count <= 480) {{
        XP_value_P5 = XP_value_P5 + 0.1;
    }}
    else {{
        xsSendChat("<AQUA>This thing you call a ceremony in my honor is a disgrace !", hamish_davelton, false) ;
    }}
}}
void activate_ceremony() {{
    hamish_tech_count++;
    second_count = -1; // CORRIGE : remise a zero du chrono
    xsEnableRule("ceremonie_bridgid");
}}
void activate_deer_count() {{
    hamish_tech_count++;
    // CORRIGE : prix et seuil d'inflation remis a zero a chaque quete
    price_increase = 5;
    xsEffectAmount(cSetAttribute, deer_statut, {ObjectAttribute.WOOD_COSTS}, deer_statut_base_cost, hamish_davelton);
    xsEnableRule("inflation_deer_status");
}}

"""
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_hamish)



def warmer_stephano_xs(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"

    list_unit = [(HeroInfo.AETHELFRITH.ID, HeroInfo.ARCHER_OF_THE_EYES.ID),
                 (HeroInfo.ARISTIDES.ID, HeroInfo.ROBIN_HOOD.ID)
        , (HeroInfo.ATAULF.ID, HeroInfo.PACAL_II.ID), (HeroInfo.ALEXANDER_NEVSKI.ID, HeroInfo.SU_DINGFANG.ID),
                 (HeroInfo.ARTAPHERNES.ID, HeroInfo.ATTILA_THE_HUN.ID),
                 (HeroInfo.ALEXANDER_DISMOUNTED.ID, HeroInfo.ARCHBISHOP.ID)
        , (HeroInfo.AMOGHAVARSHA.ID, HeroInfo.ARARIBOIA.ID)]
    list_stat = []
    xs_warmer = f"""
int warmer_stephano = -1;
const int fireTower = {BuildingInfo.FIRE_TOWER.ID};

const int stingerAbility = 128;
const float bleedValue = -45.0;
const float duration = 3.0;
const int affectTarget = 1;
void setup_warmer(){{
warmer_stephano = xsGetWorldPlayerId(6); 
int permaAuraEffects = cAuraEffectBitMultiply ;
int regen_rate = 45;
int atk_tower = 2;
int repair_size = 15;
int atk_size = 20 ;
"""
    XS_general_ID = [900, 936, 944, 912, 947, 923, 906, 912, 947]
    melee_general_ID = [906, 912, 947]
    size = len(XS_general_ID)
    xs_warmer += f"""int class_id_units_warmer = xsArrayCreateInt({size}, 0, "warmer_array_bleed");\n"""
    for i in range(len(XS_general_ID)):
        class_id = XS_general_ID[i]
        xs_warmer += f"xsArraySetInt(class_id_units_warmer, {i},{class_id});\n"
    for i in range(len(list_unit)):
        tower_body, tower = list_unit[i]
        xs_warmer += f"""
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.UNIT_TRAIT}, 8, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.TRAIT_PIECE}, {tower}, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.STANDING_GRAPHIC},2281, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.STANDING_GRAPHIC_2}, 2281, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.WALKING_GRAPHIC}, 2281, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.RUNNING_GRAPHIC}, 2281, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.DYING_GRAPHIC}, 5434, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.UNDEAD_GRAPHIC}, 5434, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.UNIT_SIZE_X}, 0.5, warmer_stephano);
xsEffectAmount(cSetAttribute,{tower_body}, {ObjectAttribute.UNIT_SIZE_Z}, 0.5, warmer_stephano);
"""
    xs_warmer += f"""
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.MOVEMENT_SPEED}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.HIT_POINTS}, 1050, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.ATTACK_RELOAD_TIME}, 3, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.ATTACK}, 256*3+8, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.MAXIMUM_RANGE}, 8, warmer_stephano); 
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.PROJECTILE_UNIT}, 367, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.UNIT_SIZE_X}, 0.5, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.UNIT_SIZE_Y}, 0.5, warmer_stephano); 
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_OUTPOST.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 4, warmer_stephano);
//---------------------------------------------------------------------------------------------------------------
//---------------------------------------------------------------------------------------------------------------
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.MOVEMENT_SPEED}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.HIT_POINTS}, 750, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.ATTACK_RELOAD_TIME}, 35, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.PROJECTILE_UNIT}, 367, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.ATTACK}, 256 * 3 + 25, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.SHOWN_ATTACK}, 25, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.MAXIMUM_RANGE}, 16, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.PROJECTILE_ARC}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FORTIFIED_TOWER.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 4, warmer_stephano); 
//---------------------------------------------------------------------------------------------------------------
xsEffectAmount(cSetAttribute,{BuildingInfo.FIRE_TOWER.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano); 
xsEffectAmount(cSetAttribute, {BuildingInfo.FIRE_TOWER.ID}, {ObjectAttribute.COMBAT_ABILITY}, 128, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.FIRE_TOWER.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 4, warmer_stephano); 
//---------------------------------------------------------------------------------------------------------------
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.TERRAIN_RESTRICTION_ID}, 4, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.HIT_POINTS}, 750, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.ATTACK_RELOAD_TIME}, 2, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.PROJECTILE_UNIT}, 1913, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.ATTACK}, 256 * 3 + 5, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.BLAST_WIDTH}, 3, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.SHOWN_ATTACK}, 5, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.MAXIMUM_RANGE}, 8, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 3, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.SEA_TOWER.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 4, warmer_stephano); 
//---------------------------------------------------------------------------------------------------------------
//---------------------------------------------------------------------------------------------------------------
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.HIT_POINTS}, 1250, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.ATTACK_RELOAD_TIME}, 4, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.PROJECTILE_UNIT}, 380, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.ATTACK}, 256 * 3 + 15, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.COMBAT_ABILITY}, 1, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.SHOWN_ATTACK}, 15, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.MAXIMUM_RANGE}, 10, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.THE_TOWER_OF_FLIES.ID}, {ObjectAttribute.BLAST_ATTACK_LEVEL}, 4, warmer_stephano);  
//---------------------------------------------------------------------------------------------------------------
bool maintenance_tower_for_tower = xsAddAura({BuildingInfo.OUTPOST.ID}, 952, warmer_stephano, {ObjectAttribute.REGENERATION_RATE}, regen_rate, repair_size, 0, cAuraDiplomacyGaiaYouAlly);  
bool maintenance_tower_for_wall = xsAddAura({BuildingInfo.OUTPOST.ID}, 927, warmer_stephano, {ObjectAttribute.REGENERATION_RATE}, regen_rate, repair_size, 0, cAuraDiplomacyGaiaYouAlly);  
xsEffectAmount(cSetAttribute,{BuildingInfo.OUTPOST.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.OUTPOST.ID}, {ObjectAttribute.COMBAT_ABILITY},  32, warmer_stephano); 
//--------------------------------------------------------------------------------------------------------------------
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.HIT_POINTS}, 1250, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.STANDING_GRAPHIC}, 621, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.STANDING_GRAPHIC_2}, 621, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.ATTACK_GRAPHIC}, 621, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.DYING_GRAPHIC}, 621, warmer_stephano);
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.UNDEAD_GRAPHIC}, 621, warmer_stephano);
bool supervision_tower = xsAddAura({BuildingInfo.ARMY_TENT_E.ID}, 952, warmer_stephano, {ObjectAttribute.ATTACK}, atk_tower, atk_size, permaAuraEffects, cAuraDiplomacyGaiaYouAlly);  
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.COMBAT_ABILITY},  32, warmer_stephano); 
xsEffectAmount(cSetAttribute,{BuildingInfo.ARMY_TENT_E.ID}, {ObjectAttribute.TRAIN_TIME}, 0, warmer_stephano);



xsResetTaskAmount();

xsTaskAmount(cTaskAttrWorkValue1, bleedValue);
xsTaskAmount(cTaskAttrWorkValue2, duration);
xsTaskAmount(cTaskAttrWorkRange, affectTarget);
xsTaskAmount(cTaskAttrSearchWaitTime, 109);
xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);

xsModifyObjectTasks(fireTower, warmer_stephano);      


    """
    xs_warmer += f"""
    for (i = 0; < xsArrayGetSize(class_id_units_warmer)) {{
        int class_id = xsArrayGetInt(class_id_units_warmer, i);
        xsTaskAmount(cTaskAttrObjectClass, class_id);
        xsModifyObjectTasks(fireTower, warmer_stephano);
        }}
"""

    xs_warmer += "}"

    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_warmer)
    return xs_warmer


def harris_galvas_xs(scenario, trigger_manager):
    XS_general_ID = [900, 936, 944, 912, 947, 923, 906, 912, 947]
    melee_general_ID = [906, 912, 947]
    size = len(XS_general_ID)
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_harris = f"""
int harrish_timer = -1;
int harris_kill = -1;
int harris_old_kill = -1;
int rage_point = -1;
int reward_rage = -1;
int rage_check = 10;
float rage_token = 0.0;
float rage_gain = 0.0;
float gain = 1.0;
float temp_gain = 0.0;
int anger_issue_event = 1;
rule combo_kill
active
minInterval 1
maxInterval 1
{{
    int harris_galvas = xsGetWorldPlayerId(7);
    harris_kill = xsPlayerAttribute(harris_galvas, kill_res);
    harrish_timer = harrish_timer + 1;
    bool check_combo = (harris_kill <= harris_old_kill) && (harrish_timer == 10) ;
    if (harris_kill > harris_old_kill){{
        harris_old_kill = harris_kill;
        harrish_timer = 0;
        rage_point = rage_point + 1;
    }}
    else if (check_combo == true) {{
        rage_point = 0;
        harrish_timer = 0;
        rage_check = 10;
    }}
    if (rage_point >= rage_check) {{
        rage_point = 0;
        rage_check = rage_check + 10;
        rage_token = xsPlayerAttribute(harris_galvas, 498); 
        rage_gain = rage_token + gain + temp_gain ;
        xsSetPlayerAttribute(harris_galvas, 498, rage_gain) ;
        xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , rage_gain, harris_galvas);
        bool boiling_rage = (anger_issue_event == 1) && (rage_check >= 410);
        if (rage_check % 2 == 0) {{
            temp_gain = temp_gain + 1.0;
        }}
    }}
    if (boiling_rage == true) {{
        xsDisplayInstructions("<GREY>Haris: RAAAAAAAAAA !!! I'M GONNA PUT MY FIST UP YOUR JAWS YOU DIRT ZOMBIFIED SOLDIER BASTARD !!!", 45, harris_galvas, {UnitInfo.HUSKARL.ID}, 0, false, true, "peak_anger_management", harris_galvas);
        gain = gain + 10;
    }}

}}
"""
    xs_harris += f"""
int class_id_units_harris_galvas = -1;
void setup_harris(){{
int harris_galvas = xsGetWorldPlayerId(7);
xsResetTaskAmount();
xsTaskAmount(cTaskAttrWorkValue1, -400);
xsTaskAmount(cTaskAttrWorkValue2, 180);
xsTaskAmount(cTaskAttrWorkRange, 0);
xsTaskAmount(cTaskAttrSearchWaitTime, {ObjectAttribute.REGENERATION_RATE});
xsTaskAmount(cTaskAttrCombatLevelFlag, 1+2);
xsTaskAmount(cTaskAttrOwnerType, 2);
xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);   
xsModifyObjectTasks({HeroInfo.HROLF_THE_GANGER.ID}, harris_galvas);     
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.HIT_POINTS}, 300, harris_galvas);
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.ATTACK}, 256*4 + 6, harris_galvas);
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.ARMOR}, 256*4 + 1, harris_galvas);
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.ARMOR}, 256*3 + 1, harris_galvas);
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.ATTACK_RELOAD_TIME}, 0.3, harris_galvas);
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.COMBAT_ABILITY}, 132, harris_galvas);
    """
    xs_harris += f"""class_id_units_harris_galvas = xsArrayCreateInt({size}, 0, "harris_galvas_array");\n"""
    for i in range(len(XS_general_ID)):
        class_id = XS_general_ID[i]
        xs_harris += f"xsArraySetInt(class_id_units_harris_galvas, {i},{class_id});\n"
    xs_harris += "}"
    xs_harris += f"""
void bone_breaking_anger(){{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , -15, harris_galvas);
xsResetTaskAmount();
xsTaskAmount(cTaskAttrWorkValue1, -0.8);
xsTaskAmount(cTaskAttrWorkValue2, 2);
xsTaskAmount(cTaskAttrWorkRange, 1);
xsTaskAmount(cTaskAttrSearchWaitTime, {ObjectAttribute.MOVEMENT_SPEED});
xsTaskAmount(cTaskAttrCombatLevelFlag, 1+2);
xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);
xsModifyObjectTasks(906, harris_galvas);

xsResetTaskAmount();
xsTaskAmount(cTaskAttrWorkValue1, -0.8);
xsTaskAmount(cTaskAttrWorkValue2, 2);
xsTaskAmount(cTaskAttrWorkRange, 1);
xsTaskAmount(cTaskAttrSearchWaitTime, {ObjectAttribute.MOVEMENT_SPEED});
xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);
xsTaskAmount(cTaskAttrCombatLevelFlag, 1+2);
xsModifyObjectTasks(912, harris_galvas);
xsEffectAmount(cSetAttribute,912, {ObjectAttribute.COMBAT_ABILITY}, 128, harris_galvas);
xsEffectAmount(cSetAttribute,906, {ObjectAttribute.COMBAT_ABILITY}, 128, harris_galvas);  

    """
    xs_harris += f"""
    for (i = 0; < xsArrayGetSize(class_id_units_harris_galvas)) {{
        int class_id = xsArrayGetInt(class_id_units_harris_galvas, i);
        xsTaskAmount(cTaskAttrObjectClass, class_id);
        xsModifyObjectTasks(906, harris_galvas);
        xsTaskAmount(cTaskAttrObjectClass, class_id);
        xsModifyObjectTasks(912, harris_galvas);
        }}
}}

void angry_arrows(){{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cSetAttribute,900, {ObjectAttribute.PROJECTILE_UNIT}, 367, harris_galvas);
xsEffectAmount(cSetAttribute,900, {ObjectAttribute.PROJECTILE_ARC}, 0, harris_galvas);
xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , -45, harris_galvas);
}}
void angry_arrows_chemistry(){{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cSetAttribute,900, {ObjectAttribute.PROJECTILE_UNIT}, 378, harris_galvas);
}}
void unraged_spirit(){{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cSetAttribute,906, {ObjectAttribute.DEAD_UNIT_ID}, {HeroInfo.HROLF_THE_GANGER.ID}, harris_galvas);
xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , -55, harris_galvas);
xsEffectAmount(cSetAttribute,{HeroInfo.HROLF_THE_GANGER.ID}, {ObjectAttribute.DEAD_UNIT_ID}, 693, harris_galvas);
}}
void CRITICAL_RAGE(){{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cSetAttribute, 912, {ObjectAttribute.MAXIMUM_CHARGE}, 160, harris_galvas);
xsEffectAmount(cSetAttribute, 912, {ObjectAttribute.RECHARGE_RATE}, 15, harris_galvas);
xsEffectAmount(cSetAttribute, 912, {ObjectAttribute.CHARGE_EVENT}, 1, harris_galvas);
xsEffectAmount(cSetAttribute, 912, {ObjectAttribute.CHARGE_TYPE}, 1, harris_galvas);
xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , -45, harris_galvas);
}}
void seething() {{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , -15, harris_galvas);
"""
    for i in range(len(XS_general_ID)):
        class_id = XS_general_ID[i]
        if class_id in melee_general_ID:
            xs_harris += f"xsEffectAmount(cAddAttribute, {class_id}, {ObjectAttribute.ATTACK}, 256*4 + 1, harris_galvas);\n"
        else:
            xs_harris += f"xsEffectAmount(cAddAttribute, {class_id}, {ObjectAttribute.ATTACK}, 256*3 + 1, harris_galvas);\n"
    xs_harris += "}"
    xs_harris += f"""
void bullheaded() {{
int harris_galvas = xsGetWorldPlayerId(7);
xsEffectAmount(cAddAttribute,{HeroInfo.ZAKARE.ID},{ObjectAttribute.STONE_COSTS} , -15, harris_galvas);
    """
    for i in range(len(XS_general_ID)):
        class_id = XS_general_ID[i]
        xs_harris += f"xsEffectAmount(cAddAttribute, {class_id}, {ObjectAttribute.HIT_POINTS}, 10, harris_galvas);\n"
    xs_harris += "}"

    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_harris)
    return xs_harris


def area_open(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_area = """
bool value = false;
    """
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_area)
    return xs_area


def wave_function(scenario, trigger_manager, vector, unit, danger_level, quantity, spawn_rate, rule_name,
                  second_area_vector):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    # Define the rule and the player
    # In XS  a comment start with //

    # For this ONE I'd like to start with an empty space to separate it form the rest
    xs_script_wave = f"""
"""
    # check if every variable is in order and unpack
    if len(unit) != len(quantity) or len(unit) != len(spawn_rate):
        raise f"Error : quantity, unit and spawn_rate must have the same lenght if it's not the case the XS code will not work check\n Unit dictionary : {unit} \n quantity : {quantity} \n spawn rate : {spawn_rate} "
    else:
        for i in range(len(unit)):
            unit_id = unit[i]
            quantity_value = quantity[i]
            spawn_rate_value = spawn_rate[i]
            xs_script_wave += f"""
//Count the total unit spawned
int totalSpawnedEnemy_{rule_name}_{unit_id}_{i} = 0;
//Is the max unit that can spawn when the rule start
int maxSpawnEnemy_{rule_name}_{unit_id}_{i} = {quantity_value};
//Spawn_rate of the unit
int SpawnRateEnemy_{rule_name}_{unit_id}_{i} = {spawn_rate_value};
    """
        # check the length because if not then it will break stuff, although the scenario is rewritten every time so it's just more a way to point it out before entering it

        xs_script_wave += f"""
// Rule name, spawn interval XS required each rule to have a different name
rule {rule_name} 
//Minimum time between the execution of the rule
minInterval 15
maxInterval 15
//Status of the rule when the game start, rule is activated in the danger rule function
inactive

{{ 
// Get player 8 real ID, lobby order mess ID 
int PlayerID = xsGetWorldPlayerId(8);
float military_pop = xsPlayerAttribute(PlayerID, 40);
"""
        if len(unit) != len(vector):
            raise f"Error : Unit and vector must be the same lenght, one vector per unit, to define a vector make list with tuple [(x_coord,y_coord,x_increment,y_increment, limit_x, limit_y), and so on and so on] "
        else:
            for i in range(len(vector)):
                if isinstance(second_area_vector, list) and second_area_vector[i] is not None:
                    # In case of the second area, we unpack it's value for XS too
                    unit_id = unit[i]
                    second_area_x, second_area_y, x_incrementation_second_area, y_incrementation_second_area, limit_x_sec_area, limit_y_sec_area, open_variable = \
                        second_area_vector[i][0]
                    xs_script_wave += f"""
    //Varible for spawning and coordinate define inside the rule, so it's reset at every interaction with the rule
    float x_spawn_sec_area_{rule_name}_{unit_id}_{i} = {second_area_x};
    float y_spawn_sec_area_{rule_name}_{unit_id}_{i} = {second_area_y};

    float base_x_spawn_sec_area_{rule_name}_{unit_id}_{i} = {second_area_x};
    float base_y_spawn_sec_area_{rule_name}_{unit_id}_{i} = {second_area_y};

    float x_incrementation_sec_area_{rule_name}_{unit_id}_{i} = {x_incrementation_second_area};
    float y_incrementation_sec_area_{rule_name}_{unit_id}_{i} = {y_incrementation_second_area};

    float limit_x_sec_area_{rule_name}_{unit_id}_{i} = {limit_x_sec_area};
    float limit_y_sec_area_{rule_name}_{unit_id}_{i} = {limit_y_sec_area};
    """

                unit_id = unit[i]
                x_spawn, y_spawn, x_incrementation, y_incrementation, limit_x, limit_y = vector[i][0]
                xs_script_wave += f"""
    //Coordinate for the normal spawn, those are always define no matter the choice
    float x_spawn_{rule_name}_{unit_id}_{i} = {x_spawn};
    float y_spawn_{rule_name}_{unit_id}_{i} = {y_spawn};

    float base_x_spawn_{rule_name}_{unit_id}_{i} = {x_spawn};
    float base_y_spawn_{rule_name}_{unit_id}_{i} = {y_spawn};

    float x_incrementation_{rule_name}_{unit_id}_{i} = {x_incrementation};
    float y_incrementation_{rule_name}_{unit_id}_{i} = {y_incrementation};

    float limit_x_{rule_name}_{unit_id}_{i} = {limit_x};
    float limit_y_{rule_name}_{unit_id}_{i} = {limit_y};
            """
    for i in range(len(unit)):
        unit_id = unit[i]
        # create the vectors depending if the secondary area is a case or not
        if not (isinstance(second_area_vector, list) and second_area_vector[i] is not None):

            vector_line = f"vector spawnPos_{rule_name}_{unit_id}_{i} = xsVectorSet(x_spawn_{rule_name}_{unit_id}_{i}, y_spawn_{rule_name}_{unit_id}_{i}, 0);"
            vector_second = None
        else:
            vector_line = f"vector spawnPos_{rule_name}_{unit_id}_{i} = xsVectorSet(x_spawn_{rule_name}_{unit_id}_{i}, y_spawn_{rule_name}_{unit_id}_{i}, 0);"
            vector_second = f"vector spawnPos_sec_area{rule_name}_{unit_id}_{i} = xsVectorSet(x_spawn_sec_area_{rule_name}_{unit_id}_{i}, y_spawn_sec_area_{rule_name}_{unit_id}_{i}, 0);"

        xs_script_wave += f"""
    // ----------------------------------------

        if ((military_pop < 600) && (totalSpawnedEnemy_{rule_name}_{unit_id}_{i} < maxSpawnEnemy_{rule_name}_{unit_id}_{i})) {{ 
        for (qty_{rule_name}_{unit_id}_{i} = 0; < SpawnRateEnemy_{rule_name}_{unit_id}_{i}) {{

"""

        if not (isinstance(second_area_vector, list) and second_area_vector[i] is not None):
            # if the second area isn't define we do a normal rule
            xs_script_wave += f"""
{vector_line}
int newUnit_{rule_name}_{unit_id}_{i} = xsCreateUnit({unit_id}, PlayerID, spawnPos_{rule_name}_{unit_id}_{i}, false, true, false);
totalSpawnedEnemy_{rule_name}_{unit_id}_{i} = totalSpawnedEnemy_{rule_name}_{unit_id}_{i} + 1;
if (x_spawn_{rule_name}_{unit_id}_{i}>= limit_x_{rule_name}_{unit_id}_{i}) {{
    y_spawn_{rule_name}_{unit_id}_{i} = y_incrementation_{rule_name}_{unit_id}_{i} + y_spawn_{rule_name}_{unit_id}_{i};
    x_spawn_{rule_name}_{unit_id}_{i} = base_x_spawn_{rule_name}_{unit_id}_{i};
}} else {{
    x_spawn_{rule_name}_{unit_id}_{i} = x_incrementation_{rule_name}_{unit_id}_{i} + x_spawn_{rule_name}_{unit_id}_{i};
}}

        }} 
        //close the for loop
        }}
        //close the security check
"""
        else:
            # if the second area is define we do a rule that check if that area has been reached the boolean, if not then we do normal spawn, but the number of unit count is double to reduce the amount of spawn
            open_variable = second_area_vector[i][0][6]
            xs_script_wave += f"""
            // "if" that check is the area is reached
             if ({open_variable}) {{
                {vector_second}
                // it's better to have the spawn function returning is ID to avoid desync
                int newUnitSEC_{rule_name}_{unit_id}_{i} = xsCreateUnit({unit_id}, PlayerID, spawnPos_sec_area{rule_name}_{unit_id}_{i}, false, true, false);
                //Total enemy count, rule disable itself when the count reached it's maximum
                totalSpawnedEnemy_{rule_name}_{unit_id}_{i} = totalSpawnedEnemy_{rule_name}_{unit_id}_{i} + 1;
                // Once X has reached is limit, it goes back to it's value and Y get an increase
                if (x_spawn_sec_area_{rule_name}_{unit_id}_{i}>= limit_x_sec_area_{rule_name}_{unit_id}_{i}) 
                {{
                    //ADD the incrementation to Y
                    y_spawn_sec_area_{rule_name}_{unit_id}_{i} = y_incrementation_sec_area_{rule_name}_{unit_id}_{i} + y_spawn_sec_area_{rule_name}_{unit_id}_{i};
                    //RESET X
                    x_spawn_sec_area_{rule_name}_{unit_id}_{i} = base_x_spawn_sec_area_{rule_name}_{unit_id}_{i};
                }} 
                else 
                {{
                // Well if X hasn't reached is value it get increase
                    x_spawn_sec_area_{rule_name}_{unit_id}_{i} = x_incrementation_sec_area_{rule_name}_{unit_id}_{i} + x_spawn_sec_area_{rule_name}_{unit_id}_{i};
                }}
             }}
            else {{
                {vector_line}
                int newUnit_{rule_name}_{unit_id}_{i} = xsCreateUnit({unit_id}, PlayerID, spawnPos_{rule_name}_{unit_id}_{i}, false, true, false);
                totalSpawnedEnemy_{rule_name}_{unit_id}_{i} = totalSpawnedEnemy_{rule_name}_{unit_id}_{i} + 2;
                // Once X has reached is limit, it goes back to it's value and Y get an increase
                if (x_spawn_{rule_name}_{unit_id}_{i}>= limit_x_{rule_name}_{unit_id}_{i}) {{
                    y_spawn_{rule_name}_{unit_id}_{i} = y_incrementation_{rule_name}_{unit_id}_{i} +  y_spawn_{rule_name}_{unit_id}_{i};
                    x_spawn_{rule_name}_{unit_id}_{i} = base_x_spawn_{rule_name}_{unit_id}_{i};
                }} else {{
                    // Well if X hasn't reached is value it get increase
                    x_spawn_{rule_name}_{unit_id}_{i} = x_incrementation_{rule_name}_{unit_id}_{i} + x_spawn_{rule_name}_{unit_id}_{i};
                }}

            }}                 
        //close the for
        }}
        // close the if
        }} 

            """
    mount_the_bool = """"""
    for i in range(len(unit)):
        unit_id = unit[i]
        if i == len(unit) - 1:

            mount_the_bool += f"""
(totalSpawnedEnemy_{rule_name}_{unit_id}_{i} >= maxSpawnEnemy_{rule_name}_{unit_id}_{i});
"""
        else:
            mount_the_bool += f"""(totalSpawnedEnemy_{rule_name}_{unit_id}_{i} >= maxSpawnEnemy_{rule_name}_{unit_id}_{i}) &&"""
    xs_script_wave += f"""
        //This if disable the rule once all unit has been spawned 
        bool check_disable_{rule_name} = {mount_the_bool}
        if (check_disable_{rule_name} == true) {{
            xsDisableSelf();
            """
    for i in range(len(unit)):
        unit_id = unit[i]
        xs_script_wave += f"""
    //Rule must be re-usable so the total count is reset when we want to disable the rule
 totalSpawnedEnemy_{rule_name}_{unit_id}_{i} = 0;
"""
    xs_script_wave += f"""
        return;
    }}

    """
    xs_script_wave += "}"
    # Write inside the XS file
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_script_wave)


def xs_variable(scenario, list_xs):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_area = ""
    for i in range(len(list_xs)):
        xs_var = list_xs[i]
        xs_variable = f"{xs_var}_variable"

        xs_area += f"""
bool {xs_variable} = false;
            """
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_area)


def xs_function_creator(scenario, list_xs):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_area = ""
    for i in range(len(list_xs)):
        xs_var = list_xs[i]
        xs_variable = f"{xs_var}_variable"
        xs_area += f"""
bool {xs_variable} = false ;
void {xs_var}_function () {{

{xs_variable} = true ;
}}
"""
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_area)


def xs_old_man_relic(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    cursed_units = [
        (UnitInfo.SPEARMAN.ID, -200, 4),
        (UnitInfo.PIKEMAN.ID, -200, 4),
        (UnitInfo.HALBERDIER.ID, -200, 4),
        (UnitInfo.SKIRMISHER.ID, -150, 2),
        (UnitInfo.ELITE_SKIRMISHER.ID, -150, 2),
        (UnitInfo.IMPERIAL_SKIRMISHER.ID, -150, 2),
    ]
    xs_old_man = """
    int old_man_classes = -1;
    void setup_old_man() {
        old_man_classes = xsArrayCreateInt(10, 0, "old_man_classes");
            xsArraySetInt(old_man_classes, 0, 900);
            xsArraySetInt(old_man_classes, 1, 904);
            xsArraySetInt(old_man_classes, 2, 906);
            xsArraySetInt(old_man_classes, 3, 912);
            xsArraySetInt(old_man_classes, 4, 913);
            xsArraySetInt(old_man_classes, 5, 918);
            xsArraySetInt(old_man_classes, 6, 923);
            xsArraySetInt(old_man_classes, 7, 936);
            xsArraySetInt(old_man_classes, 8, 944);
            xsArraySetInt(old_man_classes, 9, 947);
        }
"""
    for p in range(1, 8):
        xs_old_man += f"""
        void enchanted_boots_{p}() {{
        int player = xsGetWorldPlayerId({p});
        float speed_bonus = 1.05;

        for (i = 0; < xsArrayGetSize(old_man_classes)) {{
            int class_id_old_man = xsArrayGetInt(old_man_classes, i);
            xsEffectAmount(cMulAttribute, class_id_old_man, cMovementSpeed, speed_bonus, player);
        }}
    }}
         """
    for p in range(1, 8):
        xs_old_man += f"""
    void quartz_powder_{p}() {{
        int player = xsGetWorldPlayerId({p});
        xsEffectAmount(cAddAttribute, 906, cArmor, 256 * 4 + 5, player);
        xsEffectAmount(cAddAttribute, 906, cArmor, 256 * 3 + 3, player);
    }}

    void enchanted_wheat_{p}() {{
        int player = xsGetWorldPlayerId({p});
        for (i = 0; < xsArrayGetSize(old_man_classes)) {{
            int unit_id = xsArrayGetInt(old_man_classes, i);
            bool is_cav = (unit_id == 912) || (unit_id == 947) || (unit_id == 923) ;
            if (is_cav == true) {{
            xsEffectAmount(cMulAttribute, unit_id, cAttackReloadTime, 0.83, player);
            xsEffectAmount(cAddAttribute, unit_id, cAttack, 256 * 4 + 3, player);
            xsEffectAmount(cAddAttribute, unit_id, cArmor, -256 * 4 - 1, player);
            xsEffectAmount(cAddAttribute, unit_id, cArmor, -256 * 3 - 1, player);
            xsEffectAmount(cAddAttribute, unit_id, cHitpoints, -20, player);
            }}
        }}
    }}
    """
    for p in range(1, 8):
        xs_old_man += f"""
    void cursed_spears_{p}() {{
        int player = xsGetWorldPlayerId({p});
    """
        for n, (unit_id, bleed_value, bleed_duration) in enumerate(cursed_units):
            xs_old_man += f"""
        xsEffectAmount(cSetAttribute, {unit_id}, {ObjectAttribute.COMBAT_ABILITY}, 132, player);
        xsEffectAmount(cAddAttribute, {unit_id}, {ObjectAttribute.HIT_POINTS}, -10, player);
        xsResetTaskAmount();
        xsTaskAmount(cTaskAttrWorkValue1, {bleed_value});
        xsTaskAmount(cTaskAttrWorkValue2, {bleed_duration});
        xsTaskAmount(cTaskAttrWorkRange, 1);
        xsTaskAmount(cTaskAttrSearchWaitTime, {ObjectAttribute.REGENERATION_RATE});
        xsTaskAmount(cTaskAttrTaskType, cTaskTypeStinger);
        for (idx_{n} = 0; < xsArrayGetSize(old_man_classes)) {{
            int target_class_{n} = xsArrayGetInt(old_man_classes, idx_{n});
            bool is_siege_{n} = (target_class_{n} == 913) || (target_class_{n} == 955) || (target_class_{n} == 951) || (target_class_{n} == 954);
            if (is_siege_{n} == false) {{
                xsTaskAmount(cTaskAttrObjectClass, target_class_{n});
                xsModifyObjectTasks({unit_id}, player);
            }}
        }}

    """
        xs_old_man += "}\n"
    for p in range(1, 8):
        xs_old_man += f"""
rule old_man_point_display_{p}
    active
    minInterval 1
    maxInterval 1
{{
    int player = xsGetWorldPlayerId({p});
    float artifact_points_{p} = xsPlayerAttribute(player, 500);
    xsEffectAmount(cSetAttribute, {HeroInfo.THE_BLACK_PRINCE.ID}, {ObjectAttribute.STONE_COSTS}, artifact_points_{p}, player);
}}

int hungry_doll_time_{p} = 300;
int villager_count_{p} = 0;
int bool_sacrifice_{p} = -1;
rule count_vill_hungry_doll_{p}
    inactive
    minInterval 300
    maxInterval 601
    {{
    int player = xsGetWorldPlayerId({p});
    villager_count_{p} = xsGetObjectCount(player, 904);
    if (villager_count_{p} >= 15) {{
        bool_sacrifice_{p} = 1 ;
    }}
    else {{
        bool_sacrifice_{p} = 0;
    }}
}}
void hungry_doll_{p}() {{
    xsEnableRule("count_vill_hungry_doll_{p}");
}}

bool doll_feed_check_{p}() {{
    if (bool_sacrifice_{p} == 1) {{
        bool_sacrifice_{p} = -1;
        return (true);
    }}
    return (false);
}}

bool doll_starve_check_{p}() {{
    if (bool_sacrifice_{p} == 0) {{
        bool_sacrifice_{p} = -1;
        return (true);
    }}
    return (false);
}}

void enchanted_totem_{p}() {{
    int player = xsGetWorldPlayerId({p});
    int permaAuraEffects = 0;
    float atk_size = 3;
    float atk_reduction = -2;
    for (i = 0; < xsArrayGetSize(old_man_classes)) {{
        int totem_class = xsArrayGetInt(old_man_classes, i);
        bool is_siege = (totem_class == 913) || (totem_class == 955) || (totem_class == 951) || (totem_class == 954);
        if (is_siege == false) {{
            bool totem_aura_barrack = xsAddAura({BuildingInfo.BARRACKS.ID}, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_archery = xsAddAura({BuildingInfo.ARCHERY_RANGE.ID}, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_stable = xsAddAura({BuildingInfo.STABLE.ID}, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_siege = xsAddAura({BuildingInfo.SIEGE_WORKSHOP.ID}, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_barrack_2 = xsAddAura(20, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_barrack_3  = xsAddAura(132, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_barrack_4  = xsAddAura(498, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_archery_2 = xsAddAura(14, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_archery_3 = xsAddAura(87, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_stable_2 = xsAddAura(101, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_stable_3 = xsAddAura(153, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);
            bool totem_aura_siege_2 = xsAddAura(150, totem_class, player, {ObjectAttribute.ATTACK}, atk_reduction, atk_size, permaAuraEffects, cAuraDiplomacyNeutralEnemy);

        }}
    }}
}}

int feed_the_relic_{p} = 0;
int gold_eaten_{p} = 0;
float gold_player_{p} = 0;
float gold_deduce_{p} = 0;

rule hungry_relic_{p}
    inactive
    minInterval 25
    maxInterval 25
{{
    int player = xsGetWorldPlayerId({p});
    gold_player_{p} = xsPlayerAttribute(player, 3);
    if (gold_eaten_{p} < feed_the_relic_{p}) {{
        if (gold_player_{p} >= 200) {{
            gold_deduce_{p} = gold_player_{p} - 200;
            xsSetPlayerAttribute(player, 3, gold_deduce_{p});
            gold_eaten_{p} = gold_eaten_{p} + 200;
        }}
        else {{
            xsSetPlayerAttribute(player, 3, 0);
            gold_eaten_{p} = gold_eaten_{p} + gold_player_{p};
        }}
    }}
    else {{
        float relic_reward_{p} = xsPlayerAttribute(player, 500);
        relic_reward_{p} = relic_reward_{p} + 25;
        xsSetPlayerAttribute(player, 500, relic_reward_{p});
        xsDisableSelf();
    }}
}}

void buy_hungry_relic_{p}() {{
    feed_the_relic_{p} = xsGetRandomNumberLH(2500, 5001);
    xsEnableRule("hungry_relic_{p}");
}}

    """

    with open(xs_input_path, "a") as xs_file:
        xs_file.write(xs_old_man)
    return xs_old_man


def xs_forge(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    forge_cost = {
        "sword": 3,
        "chestplate": 6,
        "nailed": 6,
        "tipped": 5,
        "gun": 6,
        "rivet": 8,
        "silk_7": 7,
        "silk_6": 6,
        "silk_5": 5,
        "silk_4": 4,
        "silk_3": 3,
        "precious": 4,
    }
    xs_input = ""
    for p in range(1, 8):
        xs_input += f"""
int tech_archer_forge_count_{p} = 0 ;
int spent_forge_point_{p} = 0;
"""
    xs_input += """
    int forge_class = -1;
    void setup_forge() {
        forge_class = xsArrayCreateInt(10, 0, "forge_class");
            xsArraySetInt(forge_class, 0, 900);
            xsArraySetInt(forge_class, 1, 904);
            xsArraySetInt(forge_class, 2, 906);
            xsArraySetInt(forge_class, 3, 912);
            xsArraySetInt(forge_class, 4, 913);
            xsArraySetInt(forge_class, 5, 918);
            xsArraySetInt(forge_class, 6, 923);
            xsArraySetInt(forge_class, 7, 936);
            xsArraySetInt(forge_class, 8, 944);
            xsArraySetInt(forge_class, 9, 947);
        }
    """
    for p in range(1, 8):
        xs_input += f"""
        int atk_given_{p} = 1;
int count_forge_of_the_sword_{p} = 0;
void forge_of_the_sword_{p}() {{
    int player = xsGetWorldPlayerId({p});
    spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["sword"]};
    for (i = 0; < xsArrayGetSize(forge_class)) {{
        int sword_class = xsArrayGetInt(forge_class, i);
        bool is_melee = (sword_class == 906) || (sword_class == 912) || (sword_class == 947);
        if (is_melee == true) {{
            xsEffectAmount(cAddAttribute, sword_class, 9, 256 * 4 + atk_given_{p}, player);
        }}
    }}
    count_forge_of_the_sword_{p} = count_forge_of_the_sword_{p} + 1;
    if (count_forge_of_the_sword_{p} == 3) {{
        atk_given_{p} = atk_given_{p} + 1;
        count_forge_of_the_sword_{p} = 0;
    }}
}}
        """

    for p in range(1, 8):
        xs_input += f"""



    void chestplate_of_the_forge_{p}() {{
        int count_relic_{p} = 0;
        int armor_given_{p} = 1;
        int player = xsGetWorldPlayerId({p});
        spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["chestplate"]};
        int relic_capture_{p} = xsPlayerAttribute(player, 7);
        //There is no need to go over the loop if the relic count isn't at least 5
        if (relic_capture_{p} >= 5) {{ 
            for (y=0; < relic_capture_{p}) {{
                count_relic_{p} = count_relic_{p} +1 ;
                if (count_relic_{p} >= 5) {{
                armor_given_{p} = armor_given_{p} + 1;
                count_relic_{p} = 0;
                }}
            }}
        }}
        for (i = 0; < xsArrayGetSize(forge_class)) {{ 
            int armor_class = xsArrayGetInt(forge_class, i);
            bool is_melee = (armor_class == 906) || (armor_class == 912) || (armor_class == 947);
            if (is_melee == true) {{
                xsEffectAmount(cAddAttribute, armor_class, 8, 256 * 3 + armor_given_{p}, player);
                xsEffectAmount(cAddAttribute, armor_class, 8, 256 * 4 + armor_given_{p}, player);

            }}
        }}
    }}
            """
    for p in range(1, 8):
        xs_input += f"""
    int reduce_cost_silk_{p} = 0;
    bool reduce_cost_silk_cord_{p}_1() {{
        if (reduce_cost_silk_{p} == 1) {{
            return (true);
        }}
        return (false);
    }}
    bool reduce_cost_silk_cord_{p}_2() {{
        if (reduce_cost_silk_{p} == 2) {{
            return (true);
        }}
        return (false);
    }}
    bool reduce_cost_silk_cord_{p}_3() {{
        if (reduce_cost_silk_{p} == 3) {{
            return (true);
        }}
        return (false);
    }}
    void silk_coord_of_the_forge_{p}() {{
        int player = xsGetWorldPlayerId({p});
        if (reduce_cost_silk_{p} == 0) {{
            spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["silk_7"]};
        }}
        else if (reduce_cost_silk_{p} == 1) {{
            spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["silk_6"]};
        }}
        else if (reduce_cost_silk_{p} == 2) {{
            spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["silk_5"]};
        }}
        else {{
            spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["silk_4"]};
        }}
        reduce_cost_silk_{p} = reduce_cost_silk_{p} + 1;
        tech_archer_forge_count_{p} = tech_archer_forge_count_{p} + 1;
        for (i = 0; < xsArrayGetSize(forge_class)) {{
            int archer_class = xsArrayGetInt(forge_class, i);
            bool is_archer = (archer_class == 900) || (archer_class == 936);
            if (is_archer == true) {{
                xsEffectAmount(cMulAttribute, archer_class, 10, 0.95, player);
            }}
        }}
    }}
    """
    for p in range(1, 8):
        xs_input += f"""
    void tipped_arrow_of_the_forge_{p}() {{
    int player = xsGetWorldPlayerId({p});
    spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["tipped"]};
    int archer_atk_given_{p} = 1 + tech_archer_forge_count_{p} / 2;
    tech_archer_forge_count_{p} = tech_archer_forge_count_{p} + 1;
    for (i = 0; < xsArrayGetSize(forge_class)) {{ 
        int archer_class = xsArrayGetInt(forge_class, i);
        bool is_archer = (archer_class == 900) || (archer_class == 936) ;
        if (is_archer == true) {{
            xsEffectAmount(cAddAttribute, archer_class, 9, 256 * 3 + archer_atk_given_{p}, player);
        }}
    }}
}}
                """
    for p in range(1, 8):
        xs_input += f"""
void nailed_leather_of_the_forge_{p}() {{
int player = xsGetWorldPlayerId({p});
spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["nailed"]};
int archer_armor_given = 0;
int cav_archer_armor = 0;
int canon_armor = 0;
int archer_count = xsGetObjectCount(player, 900);
int cav_count = xsGetObjectCount(player, 936);
int canon_count = xsGetObjectCount(player, 944);
bool canon_supperior = (canon_count > cav_count) && (canon_count > archer_count);
bool archer_supperior = (archer_count > cav_count) && (archer_count > canon_count);
bool cav_supperior = (cav_count > archer_count) && (cav_count > canon_count);
if (archer_supperior == true) {{
    archer_armor_given = 2;
    cav_archer_armor = 1;
    canon_armor = 1;
}}
else if (canon_supperior == true) {{
    archer_armor_given = 1;
    cav_archer_armor = 1;
    canon_armor = 2;
}}
else if (cav_supperior == true) {{
    archer_armor_given = 1;
    cav_archer_armor = 2;
    canon_armor = 1;
}}
else {{
    archer_armor_given = 1;
    cav_archer_armor = 1;
    canon_armor = 1;
}}
tech_archer_forge_count_{p} = tech_archer_forge_count_{p} + 1;
xsEffectAmount(cAddAttribute, 900, 8, 256 * 3 + archer_armor_given, player);
xsEffectAmount(cAddAttribute, 936, 8, 256 * 3 + cav_archer_armor, player);
xsEffectAmount(cAddAttribute, 900, 8, 256 * 4 + archer_armor_given, player);
xsEffectAmount(cAddAttribute, 936, 8, 256 * 4 + cav_archer_armor, player);  
xsEffectAmount(cAddAttribute, 944, 8, 256 * 3 + canon_armor, player);
xsEffectAmount(cAddAttribute, 944, 8, 256 * 4 + canon_armor, player);
}}

                    """
    for p in range(1, 8):
        xs_input += f"""

int bullet_already_given_{p} = 0;

void gun_powder_of_the_forge_{p}() {{
    int player = xsGetWorldPlayerId({p});
    spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["gun"]};
    int bullet_target_{p} = spent_forge_point_{p} / 10;
    int bullet_new_{p} = bullet_target_{p} - bullet_already_given_{p};
    bullet_already_given_{p} = bullet_target_{p};
    for (i = 0; < xsArrayGetSize(forge_class)) {{
        int gun_class = xsArrayGetInt(forge_class, i);
        bool is_gun = (gun_class == 944) || (gun_class == 923);
        if (is_gun == true) {{
            xsEffectAmount(cAddAttribute, gun_class, 9, 256 * 3 + 1, player);
            if (bullet_new_{p} > 0) {{
                xsEffectAmount(cAddAttribute, gun_class, 102, bullet_new_{p}, player);
                xsEffectAmount(cAddAttribute, gun_class, 107, bullet_new_{p}, player);
            }}
        }}
    }}
}}    
        """
    for p in range(1, 8):
        xs_input += f"""
void siege_forge_tech_{p}() {{
int siege_hp_bonus = 15;
spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["rivet"]};
int player = xsGetWorldPlayerId({p});
int scorpion_get = xsGetObjectCount(player, {UnitInfo.SCORPION.ID});
int hscorpion_get = xsGetObjectCount(player, {UnitInfo.HEAVY_SCORPION.ID}); 

int mangonel_get = xsGetObjectCount(player, {UnitInfo.MANGONEL.ID});
int onagre_get = xsGetObjectCount(player, {UnitInfo.ONAGER.ID});
int Sonagre_get = xsGetObjectCount(player, {UnitInfo.SIEGE_ONAGER.ID});

int ram_get = xsGetObjectCount(player, {UnitInfo.BATTERING_RAM.ID});
int cram_get = xsGetObjectCount(player, {UnitInfo.CAPPED_RAM.ID});
int sram_get = xsGetObjectCount(player, {UnitInfo.SIEGE_RAM.ID});

int bombard = xsGetObjectCount(player, {UnitInfo.BOMBARD_CANNON.ID});
int houfnice = xsGetObjectCount(player, {UnitInfo.HOUFNICE.ID});

int treb_unpack = xsGetObjectCount(player, {UnitInfo.TREBUCHET.ID});
int treb_pack = xsGetObjectCount(player, {UnitInfo.TREBUCHET_PACKED.ID});

int rocket_cart = xsGetObjectCount(player, {UnitInfo.ROCKET_CART.ID});
int hrocket_cart = xsGetObjectCount(player, {UnitInfo.HEAVY_ROCKET_CART.ID});

int siege_tower = xsGetObjectCount(player, {UnitInfo.SIEGE_TOWER.ID}); 
int camel_treb = xsGetObjectCount(player, {UnitInfo.MOUNTED_TREBUCHET.ID}); 

int hussite_wagon = xsGetObjectCount(player, {UnitInfo.HUSSITE_WAGON.ID});
int Ehussite_wagon = xsGetObjectCount(player, {UnitInfo.ELITE_HUSSITE_WAGON.ID}); 

int organ_gun = xsGetObjectCount(player, {UnitInfo.ORGAN_GUN.ID});
int Eorgan_gun = xsGetObjectCount(player, {UnitInfo.ELITE_ORGAN_GUN.ID}); 

int count_rams = ram_get + cram_get + sram_get ;
int count_mango = mangonel_get + onagre_get + Sonagre_get ;
int count_scorpion = scorpion_get + hscorpion_get ; 
int canon_count = bombard + houfnice ;
int treb_count = treb_pack + treb_unpack ; 
int rocket_count = rocket_cart + hrocket_cart ;
int hussite_count = hussite_wagon + Ehussite_wagon;
int count_organ = organ_gun + Eorgan_gun ;

if (count_rams >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
if (count_mango >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
if (count_scorpion >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
if (canon_count >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
if (treb_count >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}if (rocket_count >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
if (hussite_count >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
if (count_organ >= 20) {{
siege_hp_bonus = siege_hp_bonus + 5;
}}
xsEffectAmount(cAddAttribute, 951, 0, siege_hp_bonus, player);
xsEffectAmount(cAddAttribute, 954, 0, siege_hp_bonus, player);
xsEffectAmount(cAddAttribute, 955, 0, siege_hp_bonus, player);
xsEffectAmount(cAddAttribute, 913, 0, siege_hp_bonus, player);

}}

"""
    for p in range(1, 8):
        xs_input += f"""
    void precious_metal_{p}() {{
        int player = xsGetWorldPlayerId({p});
        spent_forge_point_{p} = spent_forge_point_{p} + {forge_cost["precious"]};
        int count_building_{p} = 0;
        int count_convert_{p} = 0;
        int building_destroyed_{p} = xsPlayerAttribute(player, 43);
        int converted_unit_{p} = xsPlayerAttribute(player, 41);

        XP_value_P{p} = XP_value_P{p} + 0.25;

        if (building_destroyed_{p} >= 15) {{
            for (b = 0; < building_destroyed_{p}) {{
                count_building_{p} = count_building_{p} + 1;
                if (count_building_{p} >= 15) {{
                    XP_value_P{p} = XP_value_P{p} + 0.15;
                    count_building_{p} = 0;
                }}
            }}
        }}
        if (converted_unit_{p} >= 10) {{
            for (c = 0; < converted_unit_{p}) {{
                count_convert_{p} = count_convert_{p} + 1;
                if (count_convert_{p} >= 10) {{
                    XP_value_P{p} = XP_value_P{p} + 0.15;
                    count_convert_{p} = 0;
                }}
            }}
        }}
    }}
    """
    for p in range(1, 8):
        xs_input += f"""
    rule forge_display_{p}
    active
    minInterval 1
    maxInterval 1
{{
    int player = xsGetWorldPlayerId({p});
    float artifact_points_{p} = xsPlayerAttribute(player, 499);
    xsEffectAmount(cSetAttribute, {HeroInfo.GAWAIN.ID}, {ObjectAttribute.STONE_COSTS}, artifact_points_{p}, player);
}}

        """
    with open(xs_input_path, "a") as xs_file:
        xs_file.write(xs_input)
    return xs_input


def wave_activation(scenario):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    xs_input = f"""
void Desert_fortress_1_defence_function() {{
    xsEnableRule("dry_fortress_defence_area_1");
    xsEnableRule("dry_fortress_defence_area_4");
    xsEnableRule("dry_fortress_defence_area_7");
    xsEnableRule("dry_fortress_defence_area_9");
}}
void Jungle_fortress_big_function() {{
xsEnableRule("jungle_fortress_big_defence_1");
xsEnableRule("jungle_fortress_big_defence_5");
}}
void Jungle_fortress_small_function() {{
xsEnableRule("jungle_fortress_small_defence_1");
xsEnableRule("jungle_fortress_small_defence_3");
xsEnableRule("jungle_fortress_small_defence_5");
xsEnableRule("jungle_fortress_small_defence_7");
}}
void Mid_area_defence_function() {{
xsEnableRule("Mid_area_defence_1");
xsEnableRule("Mid_area_defence_5");
xsEnableRule("Mid_area_defence_10");
xsEnableRule("Mid_area_defence_14");
xsEnableRule("Mid_area_defence_18");
xsEnableRule("Mid_area_defence_22");
xsEnableRule("Mid_area_defence_27");
xsEnableRule("Mid_area_defence_32");
xsEnableRule("Mid_area_defence_36");
xsEnableRule("Mid_area_defence_40");
xsEnableRule("Mid_area_defence_44");
}}

void last_defence() {{
xsEnableRule("Final_area_defence_11");
xsEnableRule("Final_area_defence_6");
xsEnableRule("Final_area_defence_1");
xsEnableRule("Final_area_defence_16");
xsEnableRule("Final_area_defence_20");
xsEnableRule("Final_area_defence_25");
}}
"""
    with open(xs_input_path, "a") as xs_file:
        xs_file.write(xs_input)


def danger_upgrade(scenario):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    XS_general_ID = [900, 936, 944, 912, 947, 923, 906]
    building_id = [952, 903]
    xs_array = f"danger_buff_classes = xsArrayCreateInt({len(XS_general_ID)}, 0, \"danger_buff_classes\");\n"
    for i in range(len(XS_general_ID)):
        xs_array += f"    xsArraySetInt(danger_buff_classes, {i}, {XS_general_ID[i]});\n"
    xs_building = ""
    for i in range(len(building_id)):
        xs_building += f"""
        xsEffectAmount(cAddAttribute, {building_id[i]}, {ObjectAttribute.HIT_POINTS}, 10, enemy_player);
        xsEffectAmount(cAddAttribute, {building_id[i]}, {ObjectAttribute.ATTACK}, 256*3 + 1, enemy_player);"""
    xs_input = f"""
int danger_to_reach_for_buff = 50;
int what_to_buff = 1;
int reload_buff_turn = 0;
int Gaia_buff_military = 0;
int danger_buff_classes = -1;

rule danger_buff_setup
minInterval 1
maxInterval 1
active
{{
    {xs_array}
    xsDisableSelf();
}}

rule danger_buff_rule
minInterval 120
maxInterval 120
active
//bracket of the rule
{{
int enemy_player = xsGetWorldPlayerId(8);
if (danger_level >= danger_to_reach_for_buff) {{
    danger_to_reach_for_buff = danger_to_reach_for_buff + 25;
    if (what_to_buff == 1) {{
        reload_buff_turn = reload_buff_turn + 1;
        for (idx_1 = 0; < xsArrayGetSize(danger_buff_classes)) {{
            int class_id_value = xsArrayGetInt(danger_buff_classes, idx_1);
            bool check_melee = (class_id_value == 906) || (class_id_value == 912) || (class_id_value == 947);
            xsEffectAmount(cAddAttribute, class_id_value, {ObjectAttribute.HIT_POINTS}, 10, enemy_player);
            xsEffectAmount(cAddAttribute, class_id_value, {ObjectAttribute.ARMOR}, 256*4 + 1, enemy_player);
            xsEffectAmount(cAddAttribute, class_id_value, {ObjectAttribute.ARMOR}, 256*3 + 1, enemy_player);
            if (check_melee == true) {{
                xsEffectAmount(cAddAttribute, class_id_value, {ObjectAttribute.ATTACK}, 256*4 + 1, enemy_player);
            }}
            else {{
                xsEffectAmount(cAddAttribute, class_id_value, {ObjectAttribute.ATTACK}, 256*3 + 1, enemy_player);
            }}
            if (reload_buff_turn == 2) {{
                xsEffectAmount(cMulAttribute, class_id_value, {ObjectAttribute.ATTACK_RELOAD_TIME}, 0.95, enemy_player);
            }}
        }}
        if (reload_buff_turn == 2) {{
            reload_buff_turn = 0;
        }}
        {xs_building}
        what_to_buff = 2;
    }}
    else {{
        Gaia_buff_military = 1;
        what_to_buff = 1;
    }}
}}
//bracket of the rule
}}
bool gaia_buff_check() {{
    if (Gaia_buff_military == 1) {{
        return (true);
    }}
    return (false);
}}

void gaia_buff_reset() {{
    Gaia_buff_military = 0;
}}
"""
    with open(xs_input_path, "a") as xs_file:
        xs_file.write(xs_input)


def orange_unit_xs(scenario, trigger_manager):
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    aura_size = 5.0
    cutscene_size = 25.0
    jean_regen = 30  # valeur non donnée, à régler
    vlad_tower = BuildingInfo.WATCH_TOWER.ID  # tour non précisée, à remplacer
    pope_classes = [900, 906, 912, 913, 923, 936, 944, 947, 955]
    stop_classes = [900, 906, 912, 913, 923, 936, 944, 947, 955, 904]

    xs_orange = f"""
void setup_orange_unit() {{
    int enemy_player = xsGetWorldPlayerId(8);
    int gaia_player = xsGetWorldPlayerId(0);
    int addAuraEffect = 0;
    int stopAuraEffect = cAuraEffectBitMultiply;   // vitesse x 0 = arrêt
    xsEffectAmount(cSetAttribute, {BuildingInfo.BLACKSMITH.ID}, {ObjectAttribute.INVULNERABILITY_LEVEL}, 1, enemy_player);
    xsEffectAmount(cSetAttribute, {BuildingInfo.UNIVERSITY.ID}, {ObjectAttribute.INVULNERABILITY_LEVEL}, 1, enemy_player);
    xsEffectAmount(cSetAttribute, {BuildingInfo.CHIEFS_YURT.ID}, {ObjectAttribute.INVULNERABILITY_LEVEL}, 1, enemy_player);
    xsEffectAmount(cSetAttribute, {BuildingInfo.MACEDONIAN_COMMAND_POST.ID}, {ObjectAttribute.INVULNERABILITY_LEVEL}, 1, enemy_player);

    // Babur : 2 chameaux impériaux à sa mort
    xsEffectAmount(cSetAttribute, {HeroInfo.BABUR.ID}, {ObjectAttribute.DEAD_UNIT_ID}, {UnitInfo.IMPERIAL_CAMEL_RIDER.ID}, enemy_player);
    xsEffectAmount(cSetAttribute, {HeroInfo.BABUR.ID}, {ObjectAttribute.BLOOD_UNIT}, {UnitInfo.IMPERIAL_CAMEL_RIDER.ID}, enemy_player);

    // Vlad Dracula : une tour à sa mort
    xsEffectAmount(cSetAttribute, {vlad_tower}, {ObjectAttribute.TRAIN_TIME}, 0, enemy_player);
    xsEffectAmount(cSetAttribute, {HeroInfo.VLAD_DRACULA.ID}, {ObjectAttribute.DEAD_UNIT_ID}, {vlad_tower}, enemy_player);

    // Theodoric : +5 attaque infanterie
    bool theodoric_infantry = xsAddAura({HeroInfo.THEODORIC_THE_GOTH.ID}, 906, enemy_player, {ObjectAttribute.ATTACK}, 5, {aura_size}, addAuraEffect, cAuraDiplomacyYou);

    // Gawain : +5 attaque cavalerie et cavalerie légère
    bool gawain_cav = xsAddAura({HeroInfo.GAWAIN.ID}, 912, enemy_player, {ObjectAttribute.ATTACK}, 5, {aura_size}, addAuraEffect, cAuraDiplomacyYou);
    bool gawain_light_cav = xsAddAura({HeroInfo.GAWAIN.ID}, 947, enemy_player, {ObjectAttribute.ATTACK}, 5, {aura_size}, addAuraEffect, cAuraDiplomacyYou);

    // Genghis Khan : +5 attaque archers à cheval
    bool genghis_cav_archer = xsAddAura({HeroInfo.GENGHIS_KHAN.ID}, 936, enemy_player, {ObjectAttribute.ATTACK}, 5, {aura_size}, addAuraEffect, cAuraDiplomacyYou);

    // Jean Bureau : régénération siège et scorpions
    bool jean_siege = xsAddAura({HeroInfo.JEAN_BUREAU.ID}, 913, enemy_player, {ObjectAttribute.REGENERATION_RATE}, {jean_regen}, {aura_size}, addAuraEffect, cAuraDiplomacyYou);
    bool jean_scorpion = xsAddAura({HeroInfo.JEAN_BUREAU.ID}, 955, enemy_player, {ObjectAttribute.REGENERATION_RATE}, {jean_regen}, {aura_size}, addAuraEffect, cAuraDiplomacyYou);
"""
    # Pape Léon : +150 PV/min et +20 PV max pour toutes les classes
    for class_id in pope_classes:
        xs_orange += f"""
    bool pope_regen_{class_id} = xsAddAura({HeroInfo.POPE_LEO_I.ID}, {class_id}, enemy_player, {ObjectAttribute.REGENERATION_RATE}, 150, {aura_size}, addAuraEffect, cAuraDiplomacyYou);
    bool pope_hp_{class_id} = xsAddAura({HeroInfo.POPE_LEO_I.ID}, {class_id}, enemy_player, {ObjectAttribute.HIT_POINTS}, 20, {aura_size}, addAuraEffect, cAuraDiplomacyYou);
    xsEffectAmount(cSetAttribute, {BuildingInfo.BARRACKS.ID}, {ObjectAttribute.HIT_POINTS}, 5000, enemy_player);
    xsEffectAmount(cSetAttribute, {BuildingInfo.WONDER.ID}, {ObjectAttribute.HIT_POINTS}, 30000, enemy_player);


"""
    # Outpost : arrête les unités ennemies dans la zone (joueur 8 ET Gaïa)
    for owner in ("enemy_player", "0"):
        for class_id in stop_classes:
            xs_orange += f"""

    bool stop_unit_{class_id}_{'p8' if owner != '0' else 'gaia'} = xsAddAura({UnitInfo.INVISIBLE_OBJECT_A.ID}, {class_id}, {owner}, {ObjectAttribute.MOVEMENT_SPEED}, -0.99, {cutscene_size}, stopAuraEffect, cAuraDiplomacyAll);
"""
    xs_orange += "}\n"

    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs_orange)


def XP_BONUS_RULE():
    xs_input_path = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\AoE2DE\\resources\\_common\\xs\\security_breach_in_ruin.xs"
    lines_medium = ""
    lines_small = ""
    for p in range(1, 8):
        lines_medium += f"XP_value_P{p} = XP_value_P{p} + 1 ;"
        lines_small += f"XP_value_P{p} = XP_value_P{p} + 0.5 ;"
    xs = f"""
void xp_medium_increase() {{
{lines_medium}
}}
void xp_small_increase() {{
{lines_small}
}}
    """
    with open(xs_input_path, "a") as script_sister_land_pine:
        script_sister_land_pine.write(xs)