embed
<drac2>
# ==========================================
# PROPERTY CONSTRUCTION / UPGRADE
# ==========================================

GVAR_ID = "f2f0f409-08a9-4090-870c-4ba492f07c10"

args = &ARGS&
ch = character()

SIZE_ORDER = {
    "small": 1,
    "medium": 2,
    "large": 3
}

# ==========================================
# BUILDING CONFIGURATION
# ==========================================

BUILDINGS = {

    # --------------------------------------
    # COMMERCIAL
    # --------------------------------------

    "small-cart": {
        "name": "Small Cart",
        "category": "Commercial",
        "size": "small",
        "next": "medium-business",
        "plank": "Common Plank",
        "block": "Common Block",
        "materials": 100,
        "ap": 250,
        "upkeep": 75,
        "payout": 300
    },

    "medium-business": {
        "name": "Medium Business",
        "category": "Commercial",
        "size": "medium",
        "next": "large-business",
        "plank": "Uncommon Plank",
        "block": "Uncommon Block",
        "materials": 300,
        "ap": 500,
        "upkeep": 150,
        "payout": 650
    },

    "large-business": {
        "name": "Large Business",
        "category": "Commercial",
        "size": "medium",
        "next": "warehouse",
        "plank": "Rare Plank",
        "block": "Rare Block",
        "materials": 1500,
        "ap": 1000,
        "upkeep": 300,
        "payout": 1050
    },

    "warehouse": {
        "name": "Warehouse",
        "category": "Commercial",
        "size": "large",
        "next": None,
        "plank": "Very Rare Plank",
        "block": "Very Rare Block",
        "materials": 3500,
        "ap": 1200,
        "upkeep": 600,
        "payout": 1600
    },

    # --------------------------------------
    # RELIGIOUS
    # --------------------------------------

    "altar": {
        "name": "Altar",
        "category": "Religious",
        "size": "small",
        "next": "chapel",
        "plank": "Common Plank",
        "block": "Common Block",
        "materials": 200,
        "ap": 250,
        "upkeep": 25,
        "payout": 50
    },

    "chapel": {
        "name": "Chapel",
        "category": "Religious",
        "size": "medium",
        "next": "temple",
        "plank": "Uncommon Plank",
        "block": "Uncommon Block",
        "materials": 550,
        "ap": 550,
        "upkeep": 50,
        "payout": 175
    },

    "temple": {
        "name": "Temple",
        "category": "Religious",
        "size": "medium",
        "next": "cathedral",
        "plank": "Rare Plank",
        "block": "Rare Block",
        "materials": 2500,
        "ap": 1000,
        "upkeep": 100,
        "payout": 300
    },

    "cathedral": {
        "name": "Cathedral",
        "category": "Religious",
        "size": "large",
        "next": None,
        "plank": "Very Rare Plank",
        "block": "Very Rare Block",
        "materials": 5000,
        "ap": 2000,
        "upkeep": 200,
        "payout": 550
    },

    # --------------------------------------
    # RESIDENTIAL
    # --------------------------------------

    "townhouse": {
        "name": "Medium Townhouse",
        "category": "Residential",
        "size": "medium",
        "next": "large-house",
        "plank": "Common Plank",
        "block": "Common Block",
        "materials": 50,
        "ap": 550,
        "upkeep": 25,
        "payout": None
    },

    "large-house": {
        "name": "Large House",
        "category": "Residential",
        "size": "medium",
        "next": "mansion",
        "plank": "Uncommon Plank",
        "block": "Uncommon Block",
        "materials": 550,
        "ap": 950,
        "upkeep": 50,
        "payout": None
    },

    "mansion": {
        "name": "Mansion",
        "category": "Residential",
        "size": "large",
        "next": None,
        "plank": "Rare Plank",
        "block": "Rare Block",
        "materials": 1000,
        "ap": 1500,
        "upkeep": 100,
        "payout": None
    },

    # --------------------------------------
    # REFINERY
    # --------------------------------------

    "refinery-tier-1": {
        "name": "Refinery Tier 1",
        "category": "Refinery",
        "size": "large",
        "next": "refinery-tier-2",
        "plank": "Common Plank",
        "block": "Common Block",
        "materials": 50,
        "ap": 250,
        "upkeep": 50,
        "payout": 150
    },

    "refinery-tier-2": {
        "name": "Refinery Tier 2",
        "category": "Refinery",
        "size": "large",
        "next": "refinery-tier-3",
        "plank": "Uncommon Plank",
        "block": "Uncommon Block",
        "materials": 1500,
        "ap": 500,
        "upkeep": 100,
        "payout": 350
    },

    "refinery-tier-3": {
        "name": "Refinery Tier 3",
        "category": "Refinery",
        "size": "large",
        "next": "refinery-tier-4",
        "plank": "Rare Plank",
        "block": "Rare Block",
        "materials": 5750,
        "ap": 1000,
        "upkeep": 250,
        "payout": 700
    },

    "refinery-tier-4": {
        "name": "Refinery Tier 4",
        "category": "Refinery",
        "size": "large",
        "next": None,
        "plank": "Very Rare Plank",
        "block": "Very Rare Block",
        "materials": 10000,
        "ap": 2000,
        "upkeep": 500,
        "payout": 1200
    }
}

ALIASES = {
    "small cart": "small-cart",
    "small cart / stall": "small-cart",
    "medium business": "medium-business",
    "large business": "large-business",
    "warehouse": "warehouse",

    "altar": "shrine-altar",
    "shrine": "shrine-altar",
    "chapel": "chapel-oratory",
    "oratory": "chapel-oratory",
    "temple": "temple-church",
    "church": "temple-church",
    "cathedral": "cathedral-monastery",
    "monastery": "cathedral-monastery",

    "townhouse": "townhouse",
    "medium townhouse": "townhouse",
    "large house": "large-house",
    "mansion": "mansion",

    "refinery tier 1": "refinery-tier-1",
    "refinery tier 2": "refinery-tier-2",
    "refinery tier 3": "refinery-tier-3",
    "refinery tier 4": "refinery-tier-4"
}


# ==========================================
# FIRST BUILDING FOR VACANT LAND
# ==========================================

FIRST_BUILDINGS = {
    "commercial": "small-cart",
    "religious": "shrine-altar",
    "residential": "townhouse",
    "refinery": "refinery-tier-1"
}

# ==========================================
# VALIDATE ARGUMENTS
# ==========================================

if len(args) not in [1, 2]:
    err(
        "Usage:\n"
        "`!property upgrade <property_id>`\n"
        "`!property upgrade <property_id> commercial`\n"
        "`!property upgrade <property_id> religious`\n"
        "`!property upgrade <property_id> residential`\n"
        "`!property upgrade <property_id> refinery`"
    )

property_id = args[0]

# ==========================================
# LOAD GVAR
# ==========================================

try:
    data = load_json(get_gvar(GVAR_ID))
except:
    err("Unable to read the shared property GVAR.")

if "properties" not in data:
    err("The property ledger has no properties section.")

if property_id not in data["properties"]:
    err(f"Property `{property_id}` was not found.")

prop = data["properties"][property_id]

# ==========================================
# VALIDATE LAND
# ==========================================

land_size = str(prop.get("land_size", "")).lower()

if land_size not in SIZE_ORDER:
    err("This property has an invalid or missing land size.")

# ==========================================
# CHECK ACTIVE PROJECT
# ==========================================

if prop.get("active_project") is not None:
    err(
        "This property already has an active construction project.\n"
        "Finish or resolve that project before starting another."
    )

# ==========================================
# DETERMINE CONSTRUCTION TARGET
# ==========================================

building_type = prop.get("building_type")

# Normalize existing building identifiers.
if building_type:
    building_type = str(building_type).lower()
    building_type = ALIASES.get(building_type, building_type)

# VACANT LAND
if not building_type:

    if len(args) != 2:
        err(
            "This property is vacant land!\n\n"
            "Choose a construction path:\n"
            "`commercial`, `religious`, `residential`, or `refinery`."
        )

    path = args[1].lower()

    if path not in FIRST_BUILDINGS:
        err(
            "Invalid construction path.\n"
            "Choose Commercial, Religious, Residential, or Refinery."
        )

    target_type = FIRST_BUILDINGS[path]

# EXISTING BUILDING
else:

    if len(args) != 1:
        err(
            "Existing buildings automatically use their next upgrade.\n"
            "Run `!property upgrade <property_id>` without a category."
        )

    if building_type not in BUILDINGS:
        err(
            f"Building type `{building_type}` does not have a configured "
            "construction path."
        )

    next_type = BUILDINGS[building_type]["next"]

    if next_type is None:
        err("This building is already at the final construction tier.")

    target_type = next_type

# ==========================================
# LOAD TARGET CONFIGURATION
# ==========================================

target = BUILDINGS[target_type]

target_name = target["name"]
target_category = target["category"]
target_size = target["size"]

# ==========================================
# LAND SIZE CHECK
# ==========================================

if SIZE_ORDER[land_size] < SIZE_ORDER[target_size]:
    err(
        f"Your land is not large enough for **{target_name}**.\n\n"
        f"**Your Land:** {land_size.title()}\n"
        f"**Required Land:** {target_size.title()}"
    )

# ==========================================
# PROPERTY CATEGORY VALIDATION
# ==========================================

current_category = str(prop.get("category", "")).lower()

if building_type:
    current_category = BUILDINGS[building_type]["category"].lower()

if current_category not in ["", "land", target_category.lower()]:
    err(
        f"This property is registered as **{current_category.title()}** "
        f"and cannot become a {target_category} property."
    )

# ==========================================
# CREATE CONSTRUCTION PROJECT
# ==========================================

project = {
    "target": target_type,
    "target_name": target_name,
    "category": target_category,
    "target_size": target_size.title(),

    "requirements": {
        "plank": target["materials"],
        "block": target["materials"],
        "ap": target["ap"]
    },

    "plank_name": target["plank"],
    "block_name": target["block"],

    "contributed": {
        "plank": 0,
        "block": 0,
        "ap": 0
    },

    "contributors": {},

    "weekly_upkeep": target["upkeep"],
    "weekly_payout": target["payout"],

    "created_by": {
        "character_name": ch.name,
        "owner_id": str(ch.owner)
    }
}

# ==========================================
# SAVE PROJECT
# ==========================================

prop["active_project"] = project
data["properties"][property_id] = prop

try:
    set_gvar(GVAR_ID, dump_json(data))
except:
    err(
        "Unable to save the construction project.\n"
        "Check GVAR scripting permissions and editor access."
    )

# ==========================================
# EMBED
# ==========================================

T = "Construction Project Created"

D = (
    f"**{prop['name']}** is beginning construction!\n\n"
    f"**Construction Target:** {target_name}\n"
    f"**Category:** {target_category}\n"
    f"**Building Size:** {target_size.title()}\n"
    f"**Property ID:** `{property_id}`"
)

F = (
    "Construction Requirements|"
    f"**{target['plank']}:** {target['materials']:,}\n"
    f"**{target['block']}:** {target['materials']:,}\n"
    f"**Activity Points:** {target['ap']:,}\n\n"
    "The project is ready to receive contributions."
)

</drac2>
-title "{{T}}"
-desc "{{D}}"
-f "{{F}}"
-color <color>
