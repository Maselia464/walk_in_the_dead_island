from dataclasses import dataclass
from email.headerregistry import UniqueUnstructuredHeader
from importlib.metadata import requires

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
from XS import john_galverg_XS
from AoE2ScenarioParser.datasets.support.info_dataset_base import InfoDatasetBase
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
from data_tool import tech_define, object_define

from unicodedata import category
# Dictionnaire pour le script
from AoE2ScenarioParser.objects.support.area import Area
@dataclass
class technology_setup:
    name: str
    description : str
    research_time : int
    tech_id : int
    location : int
    button : int
    player : int
    enabled : bool
    cost_type : tuple
    cost_quantity : tuple
    icon_id : int
@dataclass
class object_setup:
    name: str
    description : str
    object : int
    building : int
    button : int
    player : int
    enabled_object : bool
    cost_type : tuple
    cost_quantity : tuple

def John_Galverb(scenario,trigger_manager):
    player = PlayerId.ONE
    set_up_blue_tech = [
    technology_setup(
        name="Dispatch the management",
        description="Research dispatch the management : allow you to create two extra expedition manager per research",
        tech_id =TechInfo.BLANK_TECHNOLOGY_0.ID,
        location=BuildingInfo.TENT_C.ID,
        button=1,
        enabled=True,
        player=player,
        research_time=10,
        cost_type=(Attribute.UNUSED_RESOURCE_498, None),
        cost_quantity=(1, None),
        icon_id = 19,
    ),
    technology_setup(
        name="Economie direction",
        description="Research economy direction : The workrate aura granted by the Expedition Manager is increased by 15%.",
        tech_id=TechInfo.BLANK_TECHNOLOGY_1.ID,
        location=BuildingInfo.TENT_C.ID,
        button=2,
        enabled=True,
        player=player,
        research_time=10,
        cost_type=(Attribute.UNUSED_RESOURCE_498, None),
        cost_quantity=(1, None),
        icon_id=3,
    ),
    technology_setup(
        name="Troop management",
        description="Research troop management : Healing aura effect of the expedition manager for military unit is increased by 15%, attack speed of military unit arround the expedition manager is increased by 14%",
        tech_id=TechInfo.BLANK_TECHNOLOGY_2.ID,
        location=BuildingInfo.TENT_C.ID,
        button=3,
        enabled=True,
        player=player,
        research_time=10,
        cost_type=(Attribute.UNUSED_RESOURCE_498, None),
        cost_quantity=(1, None),
        icon_id=44,
    ),
    technology_setup(
        name="extend the peremiters of action",
        description="Research extend the peremiters of action : expedition manager aura range is increased by 2 tiles ",
        tech_id=TechInfo.BLANK_TECHNOLOGY_3.ID,
        location=BuildingInfo.TENT_C.ID,
        button=4,
        enabled=True,
        player=player,
        research_time=10,
        cost_type=(Attribute.UNUSED_RESOURCE_498,None),
        cost_quantity=(1, None),
        icon_id=164,
    )
    ]
    set_up_blue_object = [
        object_setup(
            object=UnitInfo.KING.ID,
            name="Expedition manager",
            description="Create expedition manager <cost> : Certified manager by john itself, there aura effect make your villagers work faster, heal your military and make then attack faster",
            building=BuildingInfo.TENT_C.ID,
            button=6,
            enabled_object=True,
            player=player,
            cost_type =(Attribute.FOOD_STORAGE,Attribute.GOLD_STORAGE),
            cost_quantity=(250,100),
        ),
        object_setup(
            object=BuildingInfo.TENT_C.ID,
            name="Expedition tent",
            description="Create expedition tent <cost> : John Galverb expedition tent, John is able to create expedition manager from is tent and upgrade then with skill point",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(200, 75),
        ),
        object_setup(
            object=HeroInfo.ZAKARE.ID,
            name="John gang handbook",
            description="Conversions : <cost> \nA gang grows by recruiting! Convert enemy units with your monks to get better recruits every 2 levels. "
                        "10 conversions bring archers and armored bandits, 25 bring shotgun bandits and a bandit chief. "
                        "The stone is your conversion count.",
            building=BuildingInfo.TENT_C.ID,
            button=15,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.UNUSED_RESOURCE_200),
            cost_quantity=(1, 9999),
        ),
    ]
    John_gang_list=[HeroInfo.LITTLE_JOHN.ID,HeroInfo.SCYTHIAN_WILD_WOMAN.ID,HeroInfo.PRITHVI.ID,HeroInfo.IVAYLO_DISMOUNTED.ID,HeroInfo.LLYWELYN_AP_GRUFFYDD.ID,HeroInfo.MUSTAFA_PASHA.ID]
    John_gang_name=["Young bandit","Gang assasin","Gang crossbowman","Armored bandit","Bandit captain","Bandit gunner"]
    shared_trigger = None
    for cfg in set_up_blue_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id= cfg.icon_id,
        )
    for i in range (len(John_gang_name)):
        shared_trigger.new_effect.modify_attribute(
            source_player=player,
            object_list_unit_id=John_gang_list[i],
            message=John_gang_name[i],
            object_attributes=ObjectAttribute.OBJECT_NAME_ID,
            operation=Operation.SET,
            quantity=0,
        )
#All my loves to the devs of AOE2 who though that the chinese bonus has to be a float into an int for some reason
    chinese_cost_trigger = trigger_manager.add_trigger(
        name=f"Chinese tech cost fix player {player}",
        enabled=True,
        looping=False,
        execute_on_load=False,
    )
    chinese_cost_trigger.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.CHINESE.ID,
    )
    chinese_cost_trigger.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.CASTLE_AGE.ID,
    )
    for cfg in set_up_blue_tech:
        if cfg.cost_type == (Attribute.UNUSED_RESOURCE_498, None):
            tech_define(
                scenario,
                trigger_manager,
                name=cfg.name,
                description=cfg.description,
                tech_id=cfg.tech_id,
                player=cfg.player,
                location=cfg.location,
                button=cfg.button,
                enabled=cfg.enabled,
                research_time=cfg.research_time,
                cost_quantity=(2, None),
                cost_type=cfg.cost_type,
                trigger=chinese_cost_trigger,
                icon_id=cfg.icon_id,
            )
    for cfg in set_up_blue_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )
    john_galverg_XS()
    shared_trigger.new_effect.script_call(
        message="setup_aura_blue();"
    )
    joh_tech_list = [(TechInfo.BLANK_TECHNOLOGY_0.ID,"dispatch_management();"),(TechInfo.BLANK_TECHNOLOGY_1.ID,"economy_direction();"),
                     (TechInfo.BLANK_TECHNOLOGY_2.ID,"troop_management();"),(TechInfo.BLANK_TECHNOLOGY_3.ID,"extend_peremiters();")]
    for i in range (len(joh_tech_list)):
        tech,xs = joh_tech_list[i]
        technology_bonus_john = trigger_manager.add_trigger(
            name=f"John tech {tech}",
            enabled=True,
            looping=True,
            execute_on_load=True,
        )
        technology_bonus_john.new_condition.research_technology(
            source_player=player,
            technology=tech,
        )
        technology_bonus_john.new_effect.script_call(
            message=xs,
        )
        technology_bonus_john.new_effect.enable_disable_technology(
            technology=tech,
            enabled=False,
            source_player=player,
        )
        technology_bonus_john.new_effect.enable_disable_technology(
            technology=tech,
            enabled=True,
            source_player=player,
        )

GARY_TECH_PRICES = [500, 600, 720, 864, 1037, 1244, 1493, 1792, 2509, 3513, 4918, 5000]
def Gary_buerg(scenario,trigger_manager):
    player = PlayerId.TWO
    set_up_red_tech = [
        technology_setup(
            name="Digging for treasure",
            description="Start digging for treasure <cost> : Once this tech is finished you get a relic, side note : note that there is a fix cycle of digging that allow you to get more relic with this tech, cycle repeat itself",
            tech_id=TechInfo.LOOM.ID,
            location=BuildingInfo.TENT_C.ID,
            button=1,
            enabled=True,
            player=player,
            research_time=10,
            cost_type=(Attribute.GOLD_STORAGE, None),
            cost_quantity=(GARY_TECH_PRICES[0], None),
            icon_id=19,
        ),
    ]
    set_up_red_object = [
        object_setup(
            object=BuildingInfo.TENT_C.ID,
            name="Expedition tent",
            description="Create expedition tent <cost> : Gary Buerg expedition tent, Gary tent is equiped with a 7800 powermax drill that will drill for relic on any soil",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(200, 75),
        ),
    ]
    shared_trigger = None
    for cfg in set_up_red_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id=cfg.icon_id,
        )
    for cfg in set_up_red_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )
    shared_trigger.new_effect.script_call(
        message="setup_gary();"
    )
    drill_cycle = trigger_manager.add_trigger(
        name="drill cycle count",
        enabled=True,
        looping=True,
        execute_on_load=True,
    )
    drill_cycle.new_condition.research_technology(
        technology=TechInfo.LOOM.ID,
        source_player=player,
    )
    drill_cycle.new_effect.enable_disable_technology(
        source_player=player,
        technology=TechInfo.LOOM.ID,
        enabled=False,
    )
    drill_cycle.new_effect.enable_disable_technology(
        source_player=player,
        technology=TechInfo.LOOM.ID,
        enabled=True,
    )
    drill_cycle.new_effect.script_call(
        message="drill_reward();"
    )
    # ------------------------------------------------------------------------- PRIX DU FORAGE
    # Triggers en chaine comme Hamish : un seul actif a la fois, il attend gary_price_check()
    # (a chaque forage), change le prix puis active le palier suivant.
    gary_price_triggers = []
    for tier in range(1, len(GARY_TECH_PRICES)):
        gary_price_triggers.append(trigger_manager.add_trigger(
            name=f"Gary dig price tier {tier}",
            enabled=(tier == 1),
            looping=False,
        ))
    for i, price_trigger in enumerate(gary_price_triggers):
        price_trigger.new_condition.script_call(
            xs_function="gary_price_check();",
        )
        price_trigger.new_effect.change_technology_cost(
            source_player=player,
            technology=TechInfo.LOOM.ID,
            resource_1=Attribute.GOLD_STORAGE,
            resource_1_quantity=GARY_TECH_PRICES[i + 1],
        )
        if i + 1 < len(gary_price_triggers):
            price_trigger.new_effect.activate_trigger(
                trigger_id=gary_price_triggers[i + 1].trigger_id,
            )

MARKUS_PRICES = [100, 130, 169, 220, 286, 371, 483, 627, 816, 1060, 1379, 1792]
def Markus_skoliose (scenario,trigger_manager):
    player = PlayerId.THREE
    MARKUS_STATUS = " Status: red = not reached yet, available = bonus active. Do not research, it's just a display."
    impossible_search = 99999
    shared_trigger = None
    set_up_green_tech = [
        technology_setup(
            name="The very start of the exploration",
            description="the very start of the exploration : Have 3 or more outpost builded, reward : All military units +1 attacks.",
            tech_id=TechInfo.BLANK_TECHNOLOGY_0.ID,
            location=BuildingInfo.TENT_C.ID,
            button=1,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[0], None),
            icon_id=5,
        ),
        technology_setup(
            name="Upscaling the vision",
            description="Upscaling vision : Have 7 or more outpost builded and standing, reward : villagers workrate increase by 15%.",
            tech_id=TechInfo.BLANK_TECHNOLOGY_1.ID,
            location=BuildingInfo.TENT_C.ID,
            button=2,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[1], None),
            icon_id=69,
        ),
        technology_setup(
                name="Catching up on the direction",
            description="Catching up on the direction : have 12 or more outpost, reward : building cost are reduce by 10%",
            tech_id=TechInfo.BLANK_TECHNOLOGY_2.ID,
            location=BuildingInfo.TENT_C.ID,
            button=3,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[2], None),
            icon_id=170,
        ),
        technology_setup(
            name="Establishing keep defence point",
            description="Establishing keep defence point : have 25 or more outpost, rewards : tower +3 attacks.",
            tech_id=TechInfo.BLANK_TECHNOLOGY_3.ID,
            location=BuildingInfo.TENT_C.ID,
            button=4,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[3], None),
            icon_id=4,
        ),
        technology_setup(
            name="Fortified the position",
            description="Fortified the position : have 45 or more outpost, reward : castle +2 attacks and 2 extra arrows.",
            tech_id=TechInfo.BLANK_TECHNOLOGY_4.ID,
            location=BuildingInfo.TENT_C.ID,
            button=5,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[4], None),
            icon_id=113,
        ),
        technology_setup(
            name="We will see then coming",
            description="We will see then coming : Have 60 or more outpost, reward : military units gain 20% hp",
            tech_id=TechInfo.BLANK_TECHNOLOGY_5.ID,
            location=BuildingInfo.TENT_C.ID,
            button=6,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[5], None),
            icon_id=89,
        ),
        technology_setup(
            name="Establishing the trade",
            description="Establishing the trade : have 85 or more outpost Trade units give 15% more gold",
            tech_id=TechInfo.BLANK_TECHNOLOGY_6.ID,
            location=BuildingInfo.TENT_C.ID,
            button=7,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[6], None),
            icon_id=113,
        ),
        technology_setup(
            name="Opening path",
            description="Opening path : have 125 or more outpost, every 20 minutes you gain a saboteur, the saboteur are able to destroy the rocks and opening new path",
            tech_id=TechInfo.BLANK_TECHNOLOGY_7.ID,
            location=BuildingInfo.TENT_C.ID,
            button=8,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[7], None),
            icon_id=312,
        ),
        technology_setup(
            name="I see you !",
            description="I see you : Have 145 or more outpost : towers +8 attacks, infantry and cavalry gain +3 attacks and do AOE attack ",
            tech_id=TechInfo.BLANK_TECHNOLOGY_8.ID,
            location=BuildingInfo.TENT_C.ID,
            button=9,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[8], None),
            icon_id=19,
        ),
        technology_setup(
            name="Cracking the dungeon map",
            description="Cracking the dungeon map ! : have 175 or more outpost, villagers +15% workrate, trade units bring 15% more gold, building +45% hitpoints",
            tech_id=TechInfo.BLANK_TECHNOLOGY_9.ID,
            location=BuildingInfo.TENT_C.ID,
            button=10,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[9], None),
            icon_id=214,
        ),
        technology_setup(
            name="Yes Harris. KABOOM !",
            description="Yes Harris. KABOOM ! :  have 225 or more outpost, You get 5 saboteurs every 20 minutes instead of one",
            tech_id=TechInfo.BLANK_TECHNOLOGY_10.ID,
            location=BuildingInfo.TENT_C.ID,
            button=11,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[10], None),
            icon_id=39,
        ),
        technology_setup(
            name="It wasn't your fault ?",
            description="It wasn't your fault ? : have 300 or more outpost, +20 attacks for every troops, +12 attacks for tower, villagers +15% workrate",
            tech_id=TechInfo.BLANK_TECHNOLOGY_11.ID,
            location=BuildingInfo.TENT_C.ID,
            button=12,
            enabled=True,
            player=player,
            research_time=impossible_search,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(MARKUS_PRICES[11], None),
            icon_id=11,
        ),
        ]
    set_up_green_object = [
        object_setup(
            object=BuildingInfo.TENT_C.ID,
            name="Expedition tent",
            description="Build the expedition tent <cost> : Markus Skoliose expedition tent, allow you to observe all your bonuses progression depending on how much outpost you managed to build, also the saboteur appear at the tent.",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(200, 75),
        ),
        object_setup(
            object=BuildingInfo.OUTPOST.ID,
            name="Cartograph outpost",
            description="Build the Cartograph outpost <cost> : You must have eye everywhere ! your outpost allow you to map the dungeon, the more your build the more bonus you unlock... CAREFULL ! OUTPOST CANNOT BE NEXT TO EACH OTHER OR THEY WILL BE DESTROYED !!.",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=6,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(300, 125),
        ),
    ]
    for cfg in set_up_green_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description + MARKUS_STATUS,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id=cfg.icon_id,
        )
    shared_trigger.new_effect.script_call(
        message="setup_markus();"
    )
    shared_trigger.new_effect.script_call(
        message="outpost_aura_markus();"
    )
    for cfg in set_up_green_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )

def Morange_legellan(scenario,trigger_manager):
    player = PlayerId.FOUR
    shared_trigger = None
    scenario_uuid = scenario.uuid
    area = Area.from_uuid(scenario_uuid)
    set_up_yellow_tech = [
        technology_setup(
            name="Armor from Poitier",
            description="Armor from blacksmith the of Poitier  : Mercenaries gain +2 armors and +2 piercing",
            tech_id=TechInfo.BLANK_TECHNOLOGY_0.ID,
            location=BuildingInfo.TENT_C.ID,
            button=6,
            enabled=True,
            player=player,
            research_time=20,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=64,
        ),
        technology_setup(
            name="Sword from Toulouse",
            description="sword from Toulouse  : Mercenaries gain +2 attacks",
            tech_id=TechInfo.BLANK_TECHNOLOGY_1.ID,
            location=BuildingInfo.TENT_C.ID,
            button=7,
            enabled=True,
            player=player,
            research_time=20,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=17,
        ),
        technology_setup(
            name="Projectile of Breizt",
            description="Sword from Toulouse : Ranged mercenaries (expect siege) gain +2 attacks ",
            tech_id=TechInfo.BLANK_TECHNOLOGY_2.ID,
            location=BuildingInfo.TENT_C.ID,
            button=8,
            enabled=True,
            player=player,
            research_time=20,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=59,
        ),technology_setup(
            name="French charisma",
            description="French charisma : Mercenaires price is reduce by 10%",
            tech_id=TechInfo.BLANK_TECHNOLOGY_3.ID,
            location=BuildingInfo.TENT_C.ID,
            button=9,
            enabled=True,
            player=player,
            research_time=20,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=219,
        ),

        ]
    set_up_yellow_object = [
        object_setup(
            object=BuildingInfo.TENT_C.ID,
            name="Expedition tent",
            description="Build the expedition tent <cost> : Morange Legellan expedition tent, allow you to upgrade your mercenaries ",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(200, 75),
        ),
        object_setup(
            object=BuildingInfo.TRADE_WORKSHOP.ID,
            name="Mercenary Tavern",
            description="Build the mercenaries tavern <cost> : Allow you hire mercenaries to do your dirty work, carefull hiring and losing mercenaries increase the cost.",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=10,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, None),
            cost_quantity=(175, None),
        ),
        object_setup(
            object=HeroInfo.ZHOU_YU.ID,
            name="hire local mercenaries",
            description="Hire local mercenaries <cost> : Hire nine warrior from different tribe of this continent, cheap and reliable agains light enemy.",
            building=BuildingInfo.TRADE_WORKSHOP.ID,
            button=1,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.GOLD_STORAGE, None),
            cost_quantity=(150, None),
        ),
        object_setup(
            object=HeroInfo.ZHAO_YUN.ID,
            name="hire french mercenaries",
            description="Hire french mercenaries <cost> : Hire twelve french mercenaires composed of heavy infantry, cavalry and axe trownman that can destroy armor, costly but efficient",
            building=BuildingInfo.TRADE_WORKSHOP.ID,
            button=2,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.GOLD_STORAGE, None),
            cost_quantity=(500, None),
        ),
        object_setup(
            object=HeroInfo.ZAKARE.ID,
            name="hire mercenaries from the east",
            description="Hire mercenaries from the east <cost> : Hire twelve mercenaries from the east, mostly infantry with elephant archer and two fast light cav, Their cost increase very fast",
            building=BuildingInfo.TRADE_WORKSHOP.ID,
            button=3,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.GOLD_STORAGE, None),
            cost_quantity=(450, None),
        ),
        object_setup(
            object=HeroInfo.ZHANG_FEI.ID,
            name="hire the italians mercenaries",
            description="Hire mercenaries from the east <cost> : High cost mercenaries, come with strong swordman, arbalester and bombard canon to siege the enemy",
            building=BuildingInfo.TRADE_WORKSHOP.ID,
            button=4,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.GOLD_STORAGE, None),
            cost_quantity=(1050, None),
        ),
    ]
    hero_list = [HeroInfo.ZHOU_YU.ID,HeroInfo.ZHANG_FEI.ID,HeroInfo.ZAKARE.ID,HeroInfo.ZHAO_YUN.ID]
    for cfg in set_up_yellow_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id=cfg.icon_id,
        )
# All my loves to the devs of AOE2 who though that the chinese bonus has to be a float into an int for some reason
    chinese_cost_trigger = trigger_manager.add_trigger(
        name=f"Chinese tech cost fix player {player}",
        enabled=True,
        looping=False,
        execute_on_load=False,
    )
    chinese_cost_trigger.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.CHINESE.ID,
    )
    chinese_cost_trigger.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.CASTLE_AGE.ID,
    )
    for cfg in set_up_yellow_tech:
        if cfg.cost_type == (Attribute.UNUSED_RESOURCE_498, None):
            tech_define(
                scenario,
                trigger_manager,
                name=cfg.name,
                description=cfg.description,
                tech_id=cfg.tech_id,
                player=cfg.player,
                location=cfg.location,
                button=cfg.button,
                enabled=cfg.enabled,
                research_time=cfg.research_time,
                cost_quantity=(2, None),
                cost_type=cfg.cost_type,
                trigger=chinese_cost_trigger,
                icon_id=cfg.icon_id,
            )
    for cfg in set_up_yellow_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )
    shared_trigger.new_effect.script_call(
        message="setup_morrange();"
    )
    list_merc = [(HeroInfo.ZHOU_YU.ID,"local_merc();"),(HeroInfo.ZHAO_YUN.ID,"french_merc();"),(HeroInfo.ZAKARE.ID,"east_merc();"),(HeroInfo.ZHANG_FEI.ID,"italian_merc();")]
    list_tech = [(TechInfo.BLANK_TECHNOLOGY_0.ID,"armor_from_poitier();"),(TechInfo.BLANK_TECHNOLOGY_1.ID,"toulouse_sword();"),
    (TechInfo.BLANK_TECHNOLOGY_2.ID,"projectile_from_brezt();"),(TechInfo.BLANK_TECHNOLOGY_3.ID,"french_charisma();")]
    for i in range(len(list_merc)):
        setup_void_morrange = trigger_manager.add_trigger(
            name=f"Mercenaries function {list_merc[i][0]}",
            enabled=True,
            looping=True,
            execute_on_load=True,
        )
        setup_void_morrange.new_condition.objects_in_area(
            source_player=player,
            object_list=list_merc[i][0],
            quantity=1,
            **area.select_entire_map().to_dict(),
        )
        setup_void_morrange.new_effect.script_call(
            message=list_merc[i][1],
        )
        setup_void_morrange.new_effect.remove_object(
            source_player=player,
            object_list_unit_id=list_merc[i][0],
            max_units_affected=1,
            **area.select_entire_map().to_dict(),
        )
    for i in range(len(list_tech)):
        upgrade_merc = trigger_manager.add_trigger(
            name=f"Upgrade merc tech {list_tech[i][0]}",
            enabled=True,
            looping=True,
            execute_on_load=True,
        )
        upgrade_merc.new_condition.research_technology(
            source_player=player,
            technology=list_tech[i][0],
        )
        upgrade_merc.new_effect.script_call(
            message=list_tech[i][1],
        )
        upgrade_merc.new_effect.enable_disable_technology(
            source_player=player,
            enabled=False,
            technology=list_tech[i][0],
        )
        upgrade_merc.new_effect.enable_disable_technology(
            source_player=player,
            enabled=True,
            technology=list_tech[i][0],
        )
    dead_merc_count = trigger_manager.add_trigger(
        name=f"Dead merc function",
        enabled=True,
        looping=True,
        execute_on_load=True,
    )
    dead_merc_count.new_condition.objects_in_area(
        source_player=player,
        object_list=UnitInfo.INVISIBLE_OBJECT_A.ID,
        quantity=1,
        **area.select_entire_map().to_dict(),
    )
    dead_merc_count.new_effect.script_call(
        message="dead_merc_count();"
    )
    dead_merc_count.new_effect.remove_object(
        source_player=player,
        object_list_unit_id=UnitInfo.INVISIBLE_OBJECT_A.ID,
        max_units_affected=1,
        **area.select_entire_map().to_dict(),
    )


HAMISH_TECH_PRICES = [950, 1250, 1550, 1850, 2150, 2450, 2750, 3050, 3350, 3500]




def Hamish_davelton(scenario,trigger_manager):
    quest_duration_deer = 60*10
    quest_duration_kill = 60*10
    player = PlayerId.FIVE
    shared_trigger = None
    scenario_uuid = scenario.uuid
    area = Area.from_uuid(scenario_uuid)
    set_up_aqua_tech = [
        technology_setup(
            name="The call of La Morrígan ",
            description="The call of La Morrígan <cost> : For the next 30 minutes kill as many enemy units has you can ! Depending on your performance you army ge buffed",
            tech_id=TechInfo.BLANK_TECHNOLOGY_0.ID,
            location=BuildingInfo.SHRINE.ID,
            button=1,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.GOLD_STORAGE, Attribute.UNUSED_RESOURCE_498),
            cost_quantity=(HAMISH_TECH_PRICES[0], 1),  # MODIFIE : 950 au depart
            icon_id=64,
        ),
        technology_setup(
            name="The request of Cernunnos",
            description="The request of Cernunnos <cost> : the deer statut become available your villagers to build, build 20 deers statut has fast as possible, depending on your performance, your villager will get buffed and the deer status will become resource",
            tech_id=TechInfo.BLANK_TECHNOLOGY_1.ID,
            location=BuildingInfo.SHRINE.ID,
            button=2,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.GOLD_STORAGE, Attribute.UNUSED_RESOURCE_498),
            cost_quantity=(HAMISH_TECH_PRICES[0], 1),  # MODIFIE : 950 au depart
            icon_id=17,
        ),
        technology_setup(
            name="Ceremony for brigid",
            description="Ceremony for brigid : You start a ceremony for brigid, gather your villager and shaman arround your shrine to praise the goddess of the blacksmith and accelerate the ceremony, the faster it's searched the better the bonuses",
            tech_id=TechInfo.BLANK_TECHNOLOGY_2.ID,
            location=BuildingInfo.SHRINE.ID,
            button=3,
            enabled=True,
            player=player,
            research_time=600,
            cost_type=(Attribute.GOLD_STORAGE, Attribute.UNUSED_RESOURCE_498),
            cost_quantity=(1, 1),
            icon_id=59,
        ),

        ]
    set_up_aqua_object = [
        object_setup(
            object=BuildingInfo.SHRINE.ID,
            name="Expedition tent",
            description="Build the expedition shrine <cost> : Hamish expedition shrine, allow you to answer the call of the celtic gods and make your army more powerfull, also your villagers work faster arround it",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(400, 175),
        ),
        object_setup(
            object=BuildingInfo.ARMY_TENT_C.ID,
            name="Deer status",
            description="Build the deer status : Satisfy the quest of Cernunnos by building those deer status everywhere, the cost increase as you build more",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=10,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, None),
            cost_quantity=(200, None),
        ),

    ]
    for cfg in set_up_aqua_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id=cfg.icon_id,
        )
    for cfg in set_up_aqua_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )
    shared_trigger.new_effect.script_call(
        message="setup_hamish();"
    )
    shared_trigger.new_effect.modify_resource(
        source_player=player,
        tribute_list=Attribute.UNUSED_RESOURCE_498,
        quantity=1,
        operation=Operation.SET,
    )

# ------------------------------------------------------------------------- PRIX DES TECHS (NOUVEAU)
    # Triggers en chaine : un seul actif a la fois, il attend que hamish_price_check() renvoie true
    # (toutes les 3 techs), change le prix puis active le palier suivant.
    price_triggers = []
    for tier in range(1, len(HAMISH_TECH_PRICES)):
        price_triggers.append(trigger_manager.add_trigger(
            name=f"Hamish tech price tier {tier}",
            enabled=(tier == 1),
            looping=False,
        ))
    for i, price_trigger in enumerate(price_triggers):
        price_trigger.new_condition.script_call(
            xs_function="hamish_price_check();",
        )
        for tech in (TechInfo.BLANK_TECHNOLOGY_0.ID, TechInfo.BLANK_TECHNOLOGY_1.ID):
            price_trigger.new_effect.change_technology_cost(
                source_player=player,
                technology=tech,
                resource_1=Attribute.GOLD_STORAGE,
                resource_1_quantity=HAMISH_TECH_PRICES[i + 1],
                resource_2=Attribute.UNUSED_RESOURCE_498,  # garde le jeton dans le cout
                resource_2_quantity=1,
            )
        if i + 1 < len(price_triggers):
            price_trigger.new_effect.activate_trigger(
                trigger_id=price_triggers[i + 1].trigger_id,
            )

    list_unit_transform = [HeroInfo.ATAULF.ID,HeroInfo.ALGIRDAS.ID,HeroInfo.ARISTIDES.ID]
    deer_status_start = trigger_manager.add_trigger(
        name="Hamish start the cerberos quest",
        enabled=True,
        looping=True,
        execute_on_load=True,
    )
    deer_status_end = trigger_manager.add_trigger(
        name="Hamish end the cerberos quest",
        enabled=False,
        looping=True,
        execute_on_load=True,
    )
    # MODIFIE : non boucle (bouclait sans condition), nom unique
    transform = trigger_manager.add_trigger(
        name="Hamish transform deer status",
        enabled=False,
        looping=False,
        execute_on_load=True,
    )
# ------------------------------------------------------------------------- START !
    deer_status_start.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.BLANK_TECHNOLOGY_1.ID,
    )
    deer_status_start.new_effect.enable_disable_technology(  # REPETITION : reset immediat comme les techs de John
        technology=TechInfo.BLANK_TECHNOLOGY_1.ID,
        source_player=player,
        enabled=False,
    )
    deer_status_start.new_effect.enable_disable_technology(
        technology=TechInfo.BLANK_TECHNOLOGY_1.ID,
        source_player=player,
        enabled=True,
    )
    deer_status_start.new_effect.script_call(  # NOUVEAU : active l'inflation, remet le prix de la statue
        message="activate_deer_count();"
    )
    deer_status_start.new_effect.enable_disable_object(
        source_player=player,
        object_list_unit_id=BuildingInfo.ARMY_TENT_C.ID,
        enabled=True,
    )
    deer_status_start.new_effect.display_timer(
        message="Build has many deer status has you can before, you have : %d",
        timer=1,
        time_unit=TimeUnit.MINUTES_AND_SECONDS,
        display_time=quest_duration_deer,

    )
    # SUPPRIME : change_object_cost vide (le prix est remis par activate_deer_count)
    deer_status_start.new_effect.activate_trigger(
        trigger_id=deer_status_end.trigger_id,
    )
    deer_status_start.new_effect.deactivate_trigger(
        trigger_id=deer_status_start.trigger_id,
    )
#------------------------------------------------------------------------- DEER END
    deer_status_end.new_condition.timer(
        timer=quest_duration_deer,
    )
    deer_status_end.new_effect.enable_disable_object(
        source_player=player,
        object_list_unit_id=BuildingInfo.ARMY_TENT_C.ID,
        enabled=False,
    )
    deer_status_end.new_effect.remove_object(
        source_player=player,
        object_list_unit_id=BuildingInfo.ARMY_TENT_C.ID,
        object_state=ObjectState.FOUNDATION,
    )
    deer_status_end.new_effect.script_call(
        message="count_deer_status();"
    )

    deer_status_end.new_effect.activate_trigger(
        trigger_id=transform.trigger_id,
    )
    deer_status_end.new_effect.deactivate_trigger(
        trigger_id=deer_status_end.trigger_id,
    )
    deer_status_end.new_effect.remove_object(
        source_player=player,
        object_list_unit_id=BuildingInfo.ARMY_TENT_C.ID,
        object_state=ObjectState.ALIVE,
    )

# ------------------------------------------------------------------------- TRANSFORM
    for i in range (len(list_unit_transform)):
        transform.new_effect.replace_object(
            source_player=player,
            target_player=PlayerId.GAIA,
            object_list_unit_id=list_unit_transform[i],
            object_list_unit_id_2=list_unit_transform[i],
            **area.select_entire_map().to_dict(),
        )
        transform.new_effect.kill_object(
            source_player=PlayerId.GAIA,
            object_list_unit_id=list_unit_transform[i],
            **area.select_entire_map().to_dict(),
        )
    # SUPPRIME : reset de la tech Cernunnos, fait dans deer_status_start
    transform.new_effect.modify_resource(
        source_player=player,
        tribute_list=Attribute.UNUSED_RESOURCE_498,
        quantity=1,
        operation=Operation.SET,
    )
    transform.new_effect.activate_trigger(  # NOUVEAU : la quete de Cernunnos peut etre relancee
        trigger_id=deer_status_start.trigger_id,
    )

# ------------------------------------------------------------------------- LA MORRIGAN
    Kill_function_hamish_start = trigger_manager.add_trigger(
        name="Hamish start la morigan",
        enabled=True,
        looping=True,
        execute_on_load=True,
    )
    Kill_function_hamish_end = trigger_manager.add_trigger(
        name="Hamish end la morigan",
        enabled=False,
        looping=True,
        execute_on_load=True,
    )

    Kill_function_hamish_start.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.BLANK_TECHNOLOGY_0.ID,
    )
    Kill_function_hamish_start.new_effect.enable_disable_technology(  # REPETITION : reset immediat comme les techs de John
        technology=TechInfo.BLANK_TECHNOLOGY_0.ID,
        source_player=player,
        enabled=False,
    )
    Kill_function_hamish_start.new_effect.enable_disable_technology(
        technology=TechInfo.BLANK_TECHNOLOGY_0.ID,
        source_player=player,
        enabled=True,
    )
    Kill_function_hamish_start.new_effect.script_call(
        message="hamish_limit_calcul();"
    )
    Kill_function_hamish_start.new_effect.display_timer(
        message="Kill has many enemy has you can before the timer run out: %d",
        timer=1,
        time_unit=TimeUnit.MINUTES_AND_SECONDS,
        display_time=quest_duration_kill,

    )
    Kill_function_hamish_start.new_effect.activate_trigger(
        trigger_id=Kill_function_hamish_end.trigger_id,
    )
    Kill_function_hamish_start.new_effect.deactivate_trigger(
        trigger_id=Kill_function_hamish_start.trigger_id,
    )
    Kill_function_hamish_end.new_condition.timer(
        timer = quest_duration_kill,
    )
    Kill_function_hamish_end.new_effect.script_call(
        message = "kill_count_hamish();",
    )
    Kill_function_hamish_end.new_effect.modify_resource(
        source_player=player,
        tribute_list=Attribute.UNUSED_RESOURCE_498,
        quantity=1,
        operation=Operation.SET,
    )
    Kill_function_hamish_end.new_effect.activate_trigger(
        trigger_id=Kill_function_hamish_start.trigger_id,
    )
    Kill_function_hamish_end.new_effect.deactivate_trigger(
        trigger_id=Kill_function_hamish_end.trigger_id,
    )

# ------------------------------------------------------------------------- BRIGID
    ceremony_start = trigger_manager.add_trigger(
        name="Hamish start the ceremony",
        enabled=True,
        looping=True,
        execute_on_load=True,
    )
    ceremony_end = trigger_manager.add_trigger(
        name="Hamish end the ceremony",  # MODIFIE : nom unique
        enabled=False,
        looping=True,
        execute_on_load=True,
    )
    ceremony_start.new_condition.technology_state(
        source_player=player,
        technology=TechInfo.BLANK_TECHNOLOGY_2.ID,
        quantity=TechnologyState.RESEARCHING,
    )
    ceremony_start.new_effect.script_call(
        message="activate_ceremony();"
    )
    ceremony_start.new_effect.activate_trigger(
        trigger_id=ceremony_end.trigger_id,
    )
    ceremony_start.new_effect.deactivate_trigger(
        trigger_id=ceremony_start.trigger_id,
    )
    ceremony_end.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.BLANK_TECHNOLOGY_2.ID,
    )
    ceremony_end.new_effect.enable_disable_technology(  # REPETITION : reset immediat comme les techs de John
        technology=TechInfo.BLANK_TECHNOLOGY_2.ID,
        source_player=player,
        enabled=False,
    )
    ceremony_end.new_effect.enable_disable_technology(
        technology=TechInfo.BLANK_TECHNOLOGY_2.ID,
        source_player=player,
        enabled=True,
    )
    ceremony_end.new_effect.script_call(
        message="ceremonie_reward();"
    )
    ceremony_end.new_effect.modify_resource(  # NOUVEAU : la ceremonie rend le jeton
        source_player=player,
        tribute_list=Attribute.UNUSED_RESOURCE_498,
        quantity=1,
        operation=Operation.SET,
    )
    ceremony_end.new_effect.activate_trigger(
        trigger_id=ceremony_start.trigger_id,
    )
    ceremony_end.new_effect.deactivate_trigger(
        trigger_id=ceremony_end.trigger_id,
    )

def Warmer_stephano(scenario,trigger_manager):
    player = PlayerId.SIX
    shared_trigger = None
    scenario_uuid = scenario.uuid
    list_unit = [
        HeroInfo.AETHELFRITH.ID,
        HeroInfo.ARISTIDES.ID,
        HeroInfo.ATAULF.ID,
        HeroInfo.ALEXANDER_NEVSKI.ID,
        HeroInfo.ARTAPHERNES.ID,
        HeroInfo.ALEXANDER_DISMOUNTED.ID,
        HeroInfo.AMOGHAVARSHA.ID,
    ]
    list_tower_dummy =[(BuildingInfo.FORTIFIED_OUTPOST.ID,HeroInfo.ARCHER_OF_THE_EYES.ID),(BuildingInfo.FORTIFIED_TOWER.ID,HeroInfo.ROBIN_HOOD.ID)
    ,(BuildingInfo.THE_TOWER_OF_FLIES.ID,HeroInfo.PACAL_II.ID),(BuildingInfo.FIRE_TOWER.ID,HeroInfo.SU_DINGFANG.ID),
                 (BuildingInfo.SEA_TOWER.ID,HeroInfo.ATTILA_THE_HUN.ID),(BuildingInfo.OUTPOST.ID,HeroInfo.ARCHBISHOP.ID)
                 ,(BuildingInfo.ARMY_TENT_E.ID,HeroInfo.ARARIBOIA.ID)]
    area = Area.from_uuid(scenario_uuid)
    set_up_purple_tech = [
        technology_setup(
            name="Balista tower",
            description="Unlock balista tower : Unlock the balista tower equiped with a bolt that pierce thought enemy units",
            tech_id=TechInfo.BLANK_TECHNOLOGY_0.ID,
            location=BuildingInfo.TENT_C.ID,
            button=1,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=38,
        ),
        technology_setup(
            name="Unlock longbow tower",
            description="Unlock longbow tower : Unlock the longbow tower, has a huge range and deal a lot of damage but shoot very slow",
            tech_id=TechInfo.BLANK_TECHNOLOGY_1.ID,
            location=BuildingInfo.TENT_C.ID,
            button=2,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=179,
        ),
        technology_setup(
            name="Unlock gun tower",
            description="Unlock gun tower : Unlock the gun tower, decent range and damage this tower shoot bullets that break enemy armor",
            tech_id=TechInfo.BLANK_TECHNOLOGY_2.ID,
            location=BuildingInfo.TENT_C.ID,
            button=3,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=25,
        ),
        technology_setup(
            name="Unlock fire tower",
            description="Unlock fire tower: Unlock the fire tower, low range tower that shoot fast and burn enemy units",
            tech_id=TechInfo.BLANK_TECHNOLOGY_3.ID,
            location=BuildingInfo.TENT_C.ID,
            button=4,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=12,
        ),
        technology_setup(
            name="Unlock bomb tower",
            description="Unlock bomb tower: Unlock the bomb tower, has low damage and high AOE, very good at clearing ligh troops",
            tech_id=TechInfo.BLANK_TECHNOLOGY_4.ID,
            location=BuildingInfo.TENT_C.ID,
            button=6,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=39,
        ),
        technology_setup(
            name="Unlock maintenance tower",
            description="Unlock maintenance tower: doesn't attack but repair walls and towers arround it",
            tech_id=TechInfo.BLANK_TECHNOLOGY_5.ID,
            location=BuildingInfo.TENT_C.ID,
            button=7,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=60,
        ),
        technology_setup(
            name="Unlock supervision tower",
            description="Unlock supervision tower: doesn't attack give extra attack to all towers arround it",
            tech_id=TechInfo.BLANK_TECHNOLOGY_6.ID,
            location=BuildingInfo.TENT_C.ID,
            button=8,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(1, None),
            icon_id=103,
        ),

    ]
    set_up_purple_object = [
        object_setup(
            object=BuildingInfo.TENT_C.ID,
            name="Expedition tent",
            description="Build the expedition shrine <cost> : Warmer expedition tent, allow you to unlock tower for your defence workshop",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(200, 175),
        ),
        object_setup(
            object=BuildingInfo.WOODEN_FORT.ID,
            name="defence workshop",
            description="Build the defence workshop <cost> : Defensive building that allow you to build unpacked tower to deploy anywhere for your defences, a wise man said : has an engineer you must think outside the box",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=10,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, None),
            cost_quantity=(650, None),
        ),
        object_setup(
            object=HeroInfo.AETHELFRITH.ID,
            name="unpacked balista tower",
            description="Build the unpack balista tower <cost> : Special tower that fire bolt that pierce enemy, very good against grouped of enemy",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=1,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(450, 150),
        ),
        object_setup(
            object=HeroInfo.ARISTIDES.ID,
            name="unpacked longbow tower",
            description="Build the unpack longbow tower <cost> : Special tower that has a huge range and deal a lot of damage, however take a long time to reload ",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=2,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.WOOD_STORAGE),
            cost_quantity=(450, 100),
        ),
        object_setup(
            object=HeroInfo.ATAULF.ID,
            name="unpacked gun tower",
            description="Build the unpacked gun tower <cost> : tower equiped with a riffleman that shot your enemy and break their armor, has a decent range and damage a bit slow to fire, yes the riffleman is unpacked with the tower ",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=3,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.WOOD_STORAGE),
            cost_quantity=(450, 100),
        ),
        object_setup(
            object=HeroInfo.ALEXANDER_NEVSKI.ID,
            name="unpacked fire tower",
            description="Build the unpacked fire tower <cost> : Fire tower that has a low range, attack fast and barbecue your enemy ",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=4,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.WOOD_STORAGE),
            cost_quantity=(350, 250),
        ),
        object_setup(
            object=HeroInfo.ARTAPHERNES.ID,
            name="unpacked bomb tower",
            description="Build the unpacked bomb tower <cost> : Tower that bombs to the enemy, has a high aoe a low range and low damage, very good to clear light enemy ",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=6,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.WOOD_STORAGE),
            cost_quantity=(300, 200),
        ),
        object_setup(
            name="unpacked maintenance tower",
            description="Build the unpacked maintenance tower <cost> : Tower that repair walls and towers arround it ",
            object=HeroInfo.ALEXANDER_DISMOUNTED.ID,
            building=BuildingInfo.WOODEN_FORT.ID,
            button=7,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.WOOD_STORAGE),
            cost_quantity=(200, 200),
        ),
        object_setup(
            object=HeroInfo.AMOGHAVARSHA.ID,
            name="unpacked superivision tower",
            description="Build the unpacked supervision tower <cost> : Special tower that boost your tower by giving it +2 attacks",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=8,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.GOLD_STORAGE),
            cost_quantity=(350, 200),
        ),
        object_setup(
            object=HeroInfo.ZAKARE.ID,
            name="Warmer handbook",
            description="The defence workshop allow you to build different type of tower to add for your defence, once the tower is built you have to move it and use the change weapon, carefull you can't move the tower after, unlock your special tower from the expedition tent",
            building=BuildingInfo.WOODEN_FORT.ID,
            button=15,
            enabled_object=False,
            player=player,
            cost_type=(Attribute.UNUSED_RESOURCE_200, None),
            cost_quantity=(9999, None),

        ),

    ]
    for cfg in set_up_purple_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id=cfg.icon_id,
        )
    # #All my loves to the devs of AOE2 who though that the chinese bonus has to be a float into an int for some reason
    chinese_cost_trigger = trigger_manager.add_trigger(
        name=f"Chinese tech cost fix player {player}",
        enabled=True,
        looping=False,
        execute_on_load=False,
    )
    chinese_cost_trigger.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.CHINESE.ID,
    )
    chinese_cost_trigger.new_condition.research_technology(
        source_player=player,
        technology=TechInfo.CASTLE_AGE.ID,
    )
    for cfg in set_up_purple_tech:
        if cfg.cost_type == (Attribute.UNUSED_RESOURCE_498, None):
            tech_define(
                scenario,
                trigger_manager,
                name=cfg.name,
                description=cfg.description,
                tech_id=cfg.tech_id,
                player=cfg.player,
                location=cfg.location,
                button=cfg.button,
                enabled=cfg.enabled,
                research_time=cfg.research_time,
                cost_quantity=(2, None),
                cost_type=cfg.cost_type,
                trigger=chinese_cost_trigger,
                icon_id=cfg.icon_id,
            )
    for cfg in set_up_purple_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )
    shared_trigger.new_effect.script_call(
        message="setup_warmer();"
    )
    shared_trigger.new_effect.modify_resource(
        source_player=player,
        tribute_list=Attribute.UNUSED_RESOURCE_498,
        quantity=1,
        operation=Operation.SET,
    )
    tower_transform = trigger_manager.add_trigger(
        name="Transform tower",
        enabled=True,
        looping=True,
        execute_on_load=True,
    )
    for i in range (len(list_tower_dummy)):
        tower, tower_dummy = list_tower_dummy[i]
        tower_transform.new_condition.objects_in_area(
            source_player=player,
            object_list=tower_dummy,
            object_state=ObjectState.ALIVE,
            **area.select_entire_map().to_dict(),
            quantity=1,
        )
        if tower_dummy != BuildingInfo.ARMY_TENT_E.ID:
            tower_transform.new_condition.or_()
        tower_transform.new_effect.replace_object(
            source_player=player,
            target_player=player,
            object_list_unit_id=tower_dummy,
            object_list_unit_id_2=tower,
            **area.select_entire_map().to_dict(),
        )
    for i in range (len(set_up_purple_tech)):
        technology = set_up_purple_tech[i]
        unit_unlock = list_unit[i]
        tech_id = technology.tech_id
        tech_name = technology.name
        tower_transform = trigger_manager.add_trigger(
            name=f"Unlocked tower {tech_name}",
            enabled=True,
            looping=False,
            execute_on_load=True,
        )
        tower_transform.new_condition.research_technology(
            source_player=player,
            technology=tech_id,
        )
        tower_transform.new_effect.enable_disable_object(
            source_player=player,
            object_list_unit_id=unit_unlock,
        )

def Haris_galvas(scenario,trigger_manager):
    player = PlayerId.SEVEN
    shared_trigger = None
    tech_list = [(TechInfo.BLANK_TECHNOLOGY_1.ID,"bone_breaking_anger();"),(TechInfo.BLANK_TECHNOLOGY_2.ID,"angry_arrows();"),
                 (TechInfo.BLANK_TECHNOLOGY_3.ID,"unraged_spirit();"),(TechInfo.BLANK_TECHNOLOGY_4.ID,"CRITICAL_RAGE();"),
                 (TechInfo.BLANK_TECHNOLOGY_5.ID,"seething();"),(TechInfo.BLANK_TECHNOLOGY_6.ID,"bullheaded();")]
    set_up_grey_tech = [
        technology_setup(
            name="Bone breaking anger",
            description="cost 15 rage point : Infantry and cavalry make enemy slower when they hit then",
            tech_id=TechInfo.BLANK_TECHNOLOGY_1.ID,
            location=BuildingInfo.TENT_C.ID,
            button=1,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(15, None),
            icon_id=179,
        ),
        technology_setup(
            name="Angry arrows",
            description="cost 25 rage point : Archer line arrow now pierce enemy unit",
            tech_id=TechInfo.BLANK_TECHNOLOGY_2.ID,
            location=BuildingInfo.TENT_C.ID,
            button=2,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(25, None),
            icon_id=25,
        ),
        technology_setup(
            name="Too angry to die",
            description="cost 45 rage point : At death infantry units become Unraged spirit, the unraged spirit decay over time, hits very fast and break armor",
            tech_id=TechInfo.BLANK_TECHNOLOGY_3.ID,
            location=BuildingInfo.TENT_C.ID,
            button=3,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(45, None),
            icon_id=12,
        ),
        technology_setup(
            name="CRITICAL RAGE",
            description="cost 45 rage point : your calvary units gain a charge attack that deal 160 damages, takes a long time to reload ",
            tech_id=TechInfo.BLANK_TECHNOLOGY_4.ID,
            location=BuildingInfo.TENT_C.ID,
            button=4,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(45, None),
            icon_id=39,
        ),
        technology_setup(
            name="Seething",
            description="cost 15 rage point : All units gain +1 attacks, this tech is infinite",
            tech_id=TechInfo.BLANK_TECHNOLOGY_5.ID,
            location=BuildingInfo.TENT_C.ID,
            button=6,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(15, None),
            icon_id=60,
        ),
        technology_setup(
            name="Bullheaded",
            description="cost 25 rage point : All units gain +10 hp, this tech is infinite",
            tech_id=TechInfo.BLANK_TECHNOLOGY_6.ID,
            location=BuildingInfo.TENT_C.ID,
            button=7,
            enabled=True,
            player=player,
            research_time=5,
            cost_type=(Attribute.UNUSED_RESOURCE_498, None),
            cost_quantity=(25, None),
            icon_id=103,
        ),
    ]
    set_up_grey_object = [
        object_setup(
            object=BuildingInfo.TENT_C.ID,
            name="Expedition tent",
            description="Build the expedition shrine <cost> : Harris expedition tent, allow you to exchange is anger point with special tech for is army",
            building=UnitInfo.VILLAGER_MALE.ID,
            button=7,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.WOOD_STORAGE, Attribute.STONE_STORAGE),
            cost_quantity=(200, 175),
        ),
        object_setup(
            object=HeroInfo.ZAKARE.ID,
            name="Harris handbook",
            description="Rage point : <cost> \nHarris is clinicaly insane, You must kill enemy unit in a short period of time to gain rage point to spend here, the stone stone is the amount of rage point you have",
            building=BuildingInfo.TENT_C.ID,
            button=15,
            enabled_object=True,
            player=player,
            cost_type=(Attribute.STONE_STORAGE, Attribute.UNUSED_RESOURCE_200),
            cost_quantity=(1, 9999),

        ),

    ]
    for cfg in set_up_grey_tech:
        shared_trigger = tech_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            tech_id=cfg.tech_id,
            player=cfg.player,
            location=cfg.location,
            button=cfg.button,
            enabled=cfg.enabled,
            research_time=cfg.research_time,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
            icon_id=cfg.icon_id,
        )
    for cfg in set_up_grey_object:
        shared_trigger = object_define(
            scenario,
            trigger_manager,
            name=cfg.name,
            description=cfg.description,
            object=cfg.object,
            player=cfg.player,
            building=cfg.building,
            button=cfg.button,
            enabled_object=cfg.enabled_object,
            cost_quantity=cfg.cost_quantity,
            cost_type=cfg.cost_type,
            trigger=shared_trigger,
        )
    shared_trigger.new_effect.script_call(
        message="setup_harris();",
    )
    for i in range (len(tech_list)):
        tech_id, xs = tech_list[i]
        if tech_id == TechInfo.BLANK_TECHNOLOGY_6.ID or tech_id == TechInfo.BLANK_TECHNOLOGY_5.ID:
            boolean_man = True
        else:
            boolean_man = False
        tech_trigger = trigger_manager.add_trigger(
            name=f"Rage tech {tech_id}",
            enabled=True,
            looping=boolean_man
        )
        tech_trigger.new_condition.research_technology(
            source_player=player,
            technology=tech_id,
        )
        tech_trigger.new_effect.script_call(
            message=xs,
        )
        if tech_id == TechInfo.BLANK_TECHNOLOGY_6.ID or tech_id == TechInfo.BLANK_TECHNOLOGY_5.ID:
            tech_trigger.new_effect.enable_disable_technology(
                source_player=player,
                technology=tech_id,
                enabled=False,
            )
            tech_trigger.new_effect.enable_disable_technology(
                source_player=player,
                technology=tech_id,
                enabled=True,
            )

# A coller dans Class_function.py, puis appeler handbook(scenario, trigger_manager) dans main.py

HANDBOOK_BUTTON = 14  # le 7 est deja pris par la tente d'expedition de chaque classe : bouton a verifier dans l'editeur


def handbook(scenario, trigger_manager):
    handbook_description = {
        1: "Hello :)\n"
           "As Blue, you get to play John Galverb, expert in expeditions and in scams.\n"
           "Your villagers can build an expedition tent, where you can train an expedition manager. "
           "This good fella has an aura that boosts villager work rate, heals soldiers and gives them attack speed.\n"
           "Every 5 levels you can pick an upgrade for your expedition manager. "
           "Play around your expedition manager to get huge value in fights. It also works on your allies!",
        2: "Guten Tag, my petite German!\n"
           "As Red, you get to play Gary Buerg from Germany. Your whole class revolves around relics: "
           "for every 5 relics, your whole army gets +1 attack!\n"
           "You can build an expedition tent equipped with a drill that digs into the soil for relics. "
           "The price of digging increases every time you dig, until it reaches 5000 gold.",
        3: "Ouch, you got the entire team lost in a very dangerous place!\n"
           "As Green, you play Markus, and your whole existence is about playing the long game. "
           "Unlike the other players, you gain extra skill points from the special buildings in the south of the map, "
           "and building your cartograph outposts earns you even more skill points every 5 levels.\n"
           "You also have an expedition tent: every 10 levels you get to pick one tech, and the others get better for the next level up. "
           "So yeah, enjoy farming kills.",
        4: "Demat to you, you Bretonny Frenchman!\n"
           "You play Morange, an angry Frenchman, and your class revolves around mercenaries. "
           "You have access to the tavern and the expedition tent.\n"
           "The tavern lets you recruit mercenaries for gold. Be aware: the more you recruit, the more they cost. "
           "The expedition tent lets you upgrade said mercenaries every 10 levels.",
        5: "Hullo! As Aqua, you play Hamish Davelton from Scotland.\n"
           "If you don't have a PhD, it's gonna be a hard time. You have the expedition shrine, "
           "and inside said shrine you get 3 techs. Each tech gives you a quest to accomplish to help you or your team.\n"
           "If you don't do well enough, you might get a debuff instead, so be very careful how you play this.",
        6: "Mister Purple, you play Warmer Stephano, the engineer of defence.\n"
           "You have access to the expedition tent and the defence workshop. "
           "The defence workshop lets you build unpacked towers that you choose from the expedition tent. "
           "You can only pick 4 towers: one at the start, and the others every 10 levels.\n"
           "Also, ALL TOWERS get +10% HP and +2 attack every 5 levels. "
           "Now go out there and fulfill your destiny of mining stone and wood forever.",
        7: "You only trust your cousin Purple.\n"
           "Mister Grey, you play Harris. Basically, you have anger issues, "
           "and the best therapy is to break every tooth of your enemies on that rock.\n"
           "Your expedition tent lets you pick a tech if you have enough rage points. "
           "To get rage points you have to kill fast: when you kill a unit, you have 10 seconds to kill the next one, "
           "and so on and so on.",
    }
    shared_trigger = trigger_manager.add_trigger(
        name="Handbook setup"
    )
    for p in range(1, 8):
        object_define(
            scenario,
            trigger_manager,
            name="Handbook",
            description=handbook_description[p],
            object=HeroInfo.FRIAR_TUCK.ID,
            player=p,
            building=BuildingInfo.TOWN_CENTER.ID,
            button=HANDBOOK_BUTTON,
            enabled_object=True,
            cost_quantity=(10000, None),
            cost_type=(Attribute.UNUSED_RESOURCE_140, None),
            trigger=shared_trigger,
        )
        shared_trigger.new_effect.modify_attribute(
            source_player=p,
            object_list_unit_id=HeroInfo.FRIAR_TUCK.ID,
            quantity=26,
            operation=Operation.SET,
            object_attributes=ObjectAttribute.ICON_ID,
        )
