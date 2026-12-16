embed
<drac2>
# ==========================================
# PROPERTY STATUS
# ==========================================

GVAR_ID = "f2f0f409-08a9-4090-870c-4ba492f07c10"

args = &ARGS&

# ==========================================
# VALIDATE ARGUMENTS
# ==========================================

if len(args) != 1:
    err(
        "Usage:\n"
        "`!property status <property_id>`\n\n"
        "Example:\n"
        "`!property status 12`"
    )

property_id = args[0]

# ==========================================
# LOAD PROPERTY LEDGER
# ==========================================

try:
    data = load_json(get_gvar(GVAR_ID))
except:
    err("Unable to read the shared property ledger.")

if "properties" not in data:
    err("The property ledger has no properties section.")

if property_id not in data["properties"]:
    err(f"Property `{property_id}` was not found.")

prop = data["properties"][property_id]

# ==========================================
# PROPERTY DETAILS
# ==========================================

property_name = prop.get("name", "Unnamed Property")
owner = prop.get("owner", "Unknown")
land_size = str(prop.get("land_size", "Unknown")).title()
building_size = str(prop.get("building_size", "None")).title()
category = prop.get("category", "Unspecified")

building_type = prop.get("building_type")

BUILDING_NAMES = {
    "small-cart": "Small Cart / Stall",
    "medium-business": "Medium Business",
    "large-business": "Large Business",
    "warehouse": "Warehouse",
    "shrine-altar": "Shrine / Altar",
    "chapel-oratory": "Chapel / Oratory",
    "temple-church": "Temple / Church",
    "cathedral-monastery": "Cathedral / Monastery",
    "townhouse": "Medium Townhouse",
    "large-house": "Large House",
    "mansion": "Mansion",
    "refinery-tier-1": "Refinery Tier 1",
    "refinery-tier-2": "Refinery Tier 2",
    "refinery-tier-3": "Refinery Tier 3",
    "refinery-tier-4": "Refinery Tier 4"
}

if building_type:
    building_name = BUILDING_NAMES.get(
        str(building_type).lower(),
        str(building_type).replace("-", " ").title()
    )
else:
    building_name = "Vacant Land"

# ==========================================
# PROPERTY FINANCES
# ==========================================

upkeep = prop.get("weekly_upkeep")
payout = prop.get("weekly_payout")

finance_text = ""

if upkeep is not None:
    finance_text += f"**Weekly Upkeep:** {upkeep:,} gp\n"
else:
    finance_text += "**Weekly Upkeep:** Not recorded\n"

if payout is not None:
    finance_text += f"**Weekly Payout:** {payout:,} gp"
else:
    finance_text += "**Weekly Payout:** Not recorded"

# ==========================================
# BASE EMBED
# ==========================================

T = f"Property Status: {property_name}"

D = (
    f"**Property ID:** `{property_id}`\n"
    f"**Owner:** {owner}\n"
    f"**Category:** {category}\n"
    f"**Land Size:** {land_size}\n"
    f"**Building:** {building_name}\n"
    f"**Building Size:** {building_size}"
)

F = (
    f"**Property Finances:** {finance_text}\n"
    f"**Prebuilt:** {'Yes' if prop.get('is_prebuilt') else 'No'}"
)

# ==========================================
# CHECK ACTIVE CONSTRUCTION
# ==========================================

project = prop.get("active_project")

if project:

    requirements = project.get("requirements", {})
    contributed = project.get("contributed", {})

    required_planks = int(requirements.get("plank", 0))
    required_blocks = int(requirements.get("block", 0))
    required_ap = int(requirements.get("ap", 0))

    current_planks = int(contributed.get("plank", 0))
    current_blocks = int(contributed.get("block", 0))
    current_ap = int(contributed.get("ap", 0))

    remaining_planks = max(0, required_planks - current_planks)
    remaining_blocks = max(0, required_blocks - current_blocks)
    remaining_ap = max(0, required_ap - current_ap)

    plank_name = project.get("plank_name", "Plank")
    block_name = project.get("block_name", "Block")

    # ======================================
    # INDIVIDUAL RESOURCE PROGRESS
    # ======================================

    def percentage(current, required):
        if required <= 0:
            return 100
        return min(100, int((current / required) * 100))

    plank_progress = percentage(current_planks, required_planks)
    block_progress = percentage(current_blocks, required_blocks)
    ap_progress = percentage(current_ap, required_ap)

    # ======================================
    # CONSTRUCTION EMBED
    # ======================================

    construction_text = (
        f"**Target:** {project.get('target_name', 'Unknown')}\n"
        f"**Category:** {project.get('category', category)}\n"
        f"**Building Size:** {project.get('target_size', 'Unknown')}"
    )

    progress_text = (
        f"**{plank_name}:** "
        f"{current_planks:,} / {required_planks:,} "
        f"({plank_progress}%)\n"
        f"Remaining: {remaining_planks:,}\n\n"
        f"**{block_name}:** "
        f"{current_blocks:,} / {required_blocks:,} "
        f"({block_progress}%)\n"
        f"Remaining: {remaining_blocks:,}\n\n"
        f"**Activity Points:** "
        f"{current_ap:,} / {required_ap:,} "
        f"({ap_progress}%)\n"
        f"Remaining: {remaining_ap:,}"
    )

    F += (
        f"\n{construction_text}\n"
        f"{progress_text}"
    )

    # ======================================
    # PROJECT CONTRIBUTORS
    # ======================================

    contributors = project.get("contributors", {})

    if contributors:
        contributor_text = ""

        for contributor in contributors.values():
            contributor_name = contributor.get(
                "character_name", "Unknown"
            )

            contributor_text += (
                f"**{contributor_name}**\n"
                f"Planks: {int(contributor.get('plank', 0)):,} | "
                f"Blocks: {int(contributor.get('block', 0)):,} | "
                f"AP: {int(contributor.get('ap', 0)):,}\n"
            )

    else:
        F += (
            "\nNo contributions have been made yet."
        )

else:

    F += (
        "\nThere is no active construction project."
    )

</drac2>
-title "{{T}}"
-desc "{{D}}"
-f "{{F}}"
-color <color>
