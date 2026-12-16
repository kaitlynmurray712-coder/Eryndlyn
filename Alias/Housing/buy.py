embed
<drac2>
# ==========================================
# PROPERTY MANAGEMENT
# BUY LAND / BUY PROPERTY
# ==========================================

GVAR_ID = "f2f0f409-08a9-4090-870c-4ba492f07c10"

LAND_PRICES = {
    "small": 1500,
    "medium": 3000,
    "large": 7000
}

SIZE_ORDER = {
    "small": 1,
    "medium": 2,
    "large": 3
}

# Add prebuilt prices here later.
# Format: "plot|building|type": price


# ==========================================
# PREBUILT PROPERTY CONFIGURATION
# ==========================================

PREBUILT_PROPERTIES = {
    # RESIDENTIAL
    "condo": {
        "name": "Condo",
        "category": "Residential",
        "size": "small"
    },
    "townhouse": {
        "name": "Townhouse",
        "category": "Residential",
        "size": "medium"
    },
    "large-house": {
        "name": "Large House",
        "category": "Residential",
        "size": "medium"
    },
    "mansion": {
        "name": "Mansion",
        "category": "Residential",
        "size": "large"
    },

    # COMMERCIAL
    "small-cart": {
        "name": "Small Cart",
        "category": "Commercial",
        "size": "small"
    },
    "medium-business": {
        "name": "Medium Business",
        "category": "Commercial",
        "size": "medium"
    },
    "large-business": {
        "name": "Large Business",
        "category": "Commercial",
        "size": "medium"
    },
    "warehouse": {
        "name": "Warehouse",
        "category": "Commercial",
        "size": "large"
    },

    # RELIGIOUS
    "altar": {
        "name": "Altar",
        "category": "Religious",
        "size": "small"
    },
    "chapel": {
        "name": "Chapel",
        "category": "Religious",
        "size": "medium"
    },
    "temple": {
        "name": "Temple",
        "category": "Religious",
        "size": "medium"
    },
    "cathedral": {
        "name": "Cathedral",
        "category": "Religious",
        "size": "large"
    }
}

PREBUILT_PRICES = {
    "condo": 2500,
    "townhouse": 5500,
    "large-house": 9500,
    "mansion": 15000,
    "small-cart": 2500,
    "medium-business": 5000,
    "large-business": 10000,
    "warehouse": 20000,
    "altar": 2500,
    "chapel": 5000,
    "temple": 10000,
    "cathedral": 20000
 }

args = &ARGS&
ch = character()

# ------------------------------------------
# COMMAND ROUTING
# ------------------------------------------

if len(args) < 3:
    err(
        "Usage:\n"
        "`!property buy land <size> <name>`\n"
        "`!property buy property <type> <name>"
    )

purchase_type = args[0].lower()

# ------------------------------------------
# BUY LAND
# ------------------------------------------

if purchase_type == "land":

    if len(args) < 3:
        err("Usage: `!property buy land <size> <name>`")

    land_size = args[1].lower()
    property_name = " ".join(args[2:])

    if land_size not in LAND_PRICES:
        err("Invalid plot size. Choose Small, Medium, or Large.")

    price = LAND_PRICES[land_size]

    building_type = None
    building_size = None
    is_prebuilt = False

    T = "Land Purchase Successful"
    D = (
        f"**{property_name}** has been purchased!\n\n"
        "An empty plot of land is now registered "
        "under your character."
    )

    F = (
        "Property Details|"
        f"**Plot Size:** {land_size.title()}\n"
        "**Property Type:** Vacant Land\n"
        f"**Purchase Price:** {price} gp"
    )

# ------------------------------------------
# BUY PREBUILT PROPERTY
# ------------------------------------------


elif purchase_type == "property":

    if len(args) < 4:
        err(
            "Usage: `!property buy property "
            "<type> <plot size> <name>`"
        )

    property_type = args[1].lower()
    property_name = " ".join(args[2:])

    if property_type not in PREBUILT_PROPERTIES:
        err(
            "Invalid property type!\n"
            "Available: Condo, Townhouse, Large House, "
            "Mansion, Small Cart, Medium Business, "
            "Large Business, Warehouse, Altar, Chapel, "
            "Temple, Cathedral."
        )

    property_info = PREBUILT_PROPERTIES[property_type]

    building_size = property_info["size"]
    land_size = building_size
    building_type = property_info["name"]
    property_category = property_info["category"]

    if property_type not in PREBUILT_PRICES:
        err(
            "A purchase price has not been configured "
            f"for {building_type}."
        )

    price = PREBUILT_PRICES[property_type]
    is_prebuilt = True

    T = "Property Purchase Successful"

    D = (
        f"**{property_name}** has been purchased!\n\n"
        "Your prebuilt property is now registered "
        "in the shared property ledger."
    )

    F = (
        "Property Details|"
        f"**Category:** {property_category}\n"
        f"**Property Type:** {building_type}\n"
        f"**Plot Size:** {land_size.title()}\n"
        f"**Building Size:** {building_size.title()}\n"
        f"**Purchase Price:** {price} gp"
    )

# ------------------------------------------
# INVALID SUBCOMMAND
# ------------------------------------------

else:
    err("Choose either `land` or `property`.")

# ------------------------------------------
# STOP IF PREBUILT PRICE IS MISSING
# ------------------------------------------


# --------------------------------------
# CHECK GOLD
# --------------------------------------

if ch.coinpurse.total < price:
    T = "Insufficient Funds"
    D = (
        "You cannot afford this property!\n\n"
        f"**Required:** {price} gp\n"
        f"**Available:** {ch.coinpurse.total} gp"
    )

    F = "Purchase Status|No gold was deducted. No property was registered."

else:

    # ----------------------------------
    # LOAD SHARED PROPERTY GVAR
    # ----------------------------------

    try:
        data = load_json(get_gvar(GVAR_ID))
    except:
        err("Unable to read the property GVAR.")

    if "properties" not in data:
        data["properties"] = {}

    if "next_id" not in data:
        data["next_id"] = 1

    # ----------------------------------
    # GENERATE UNIQUE PROPERTY ID
    # ----------------------------------

    property_id = "property_" + str(data["next_id"])

    while property_id in data["properties"]:
        data["next_id"] += 1
        property_id = "property_" + str(data["next_id"])

    # ----------------------------------
    # CREATE PROPERTY
    # ----------------------------------

    new_property = {
        "name": property_name,
        "owner": str(ch.owner),
        "purchaser": {
            "character_id": str(ch.owner),
            "character_name": ch.name
        },
        "land_size": land_size.title(),
        "building_type": building_type,
        "building_size": building_size.title() if building_size else None,
        "is_prebuilt": is_prebuilt,
        "category": property_category if is_prebuilt else "Land",
        "business": {
            "is_business": (
                is_prebuilt and property_category == "Commercial"
            ),
            "active_project": None
        },
        "contributors": {}
    }

    data["properties"][property_id] = new_property
    data["next_id"] += 1

    # ----------------------------------
    # SAVE GVAR AND DEDUCT GOLD
    # ----------------------------------

    set_gvar(GVAR_ID, dump_json(data))
    ch.coinpurse.modify_coins(gp=-price)

    # ----------------------------------
    # SUCCESS EMBED
    # ----------------------------------

    T = (
        "Land Purchase Successful"
        if purchase_type == "land"
        else "Property Purchase Successful"
    )

    D = (
        f"**{property_name}** has officially been registered!\n\n"
        "Your purchase has been recorded in the "
        "shared property ledger."
    )

    F = (
        "Property Details|"
        f"**Property ID:** `{property_id}`\n"
        f"**Plot Size:** {land_size.title()}\n"
        f"**Building:** {building_type if is_prebuilt else 'Vacant Land'}\n"
        f"**Purchased By:** {ch.name}\n"
        f"**Purchase Price:** {price} gp"
    )

</drac2>
-title "{{T}}"
-desc "{{D}}"
-f "{{F}}"
-color <color>
