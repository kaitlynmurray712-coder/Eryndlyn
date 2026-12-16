embed
<drac2>
# ==========================================
# PROPERTY CONSTRUCTION CONTRIBUTIONS
# ==========================================

GVAR_ID = "f2f0f409-08a9-4090-870c-4ba492f07c10"

args = &ARGS&
ch = character()

# ==========================================
# VALIDATE ARGUMENTS
# ==========================================

if len(args) != 4:
    err(
        "Usage:\n"
        "`!property contribute <property_id> <planks> <blocks> <AP>`\n\n"
        "Example:\n"
        "`!property contribute 12 100 500 16`"
    )

property_id = args[0]

try:
    plank_amount = int(args[1])
    block_amount = int(args[2])
    ap_amount = int(args[3])
except:
    err("Plank, block, and AP contributions must be whole numbers.")

if min(plank_amount, block_amount, ap_amount) < 0:
    err("You cannot contribute negative amounts.")

if plank_amount + block_amount + ap_amount == 0:
    err("You must contribute at least one resource.")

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
# FIND ACTIVE PROJECT
# ==========================================

project = prop.get("active_project")

if not project:
    err(
        f"**{prop.get('name', 'This property')}** "
        "does not currently have an active construction project."
    )

requirements = project.get("requirements", {})
contributed = project.get("contributed", {})

required_planks = int(requirements.get("plank", 0))
required_blocks = int(requirements.get("block", 0))
required_ap = int(requirements.get("ap", 0))

current_planks = int(contributed.get("plank", 0))
current_blocks = int(contributed.get("block", 0))
current_ap = int(contributed.get("ap", 0))

plank_name = project.get("plank_name", "Plank")
block_name = project.get("block_name", "Block")

# ==========================================
# CHECK REMAINING REQUIREMENTS
# ==========================================

remaining_planks = required_planks - current_planks
remaining_blocks = required_blocks - current_blocks
remaining_ap = required_ap - current_ap

if plank_amount > remaining_planks:
    err(
        f"The project only needs **{remaining_planks:,} "
        f"{plank_name}** more."
    )

if block_amount > remaining_blocks:
    err(
        f"The project only needs **{remaining_blocks:,} "
        f"{block_name}** more."
    )

if ap_amount > remaining_ap:
    err(
        f"The project only needs **{remaining_ap:,} Activity Points** more."
    )

# ==========================================
# LOAD CHARACTER INVENTORY
# ==========================================

try:
    bags_raw = ch.get_cvar("bags")
    bags = load_json(bags_raw)
except:
    err("Unable to read your inventory bags.")



# ==========================================
# CASE-INSENSITIVE INVENTORY SEARCH
# ==========================================

def find_item_key(contents, item_name):
    wanted = item_name.strip().lower()

    for existing_name in contents:
        if str(existing_name).strip().lower() == wanted:
            return existing_name

    return None

# ==========================================
# COUNT MATERIALS ACROSS ALL BAGS
# ==========================================

available_planks = 0
available_blocks = 0

for bag in bags:
    if len(bag) < 2:
        continue

    contents = bag[1]

    plank_key = find_item_key(contents, plank_name)
    block_key = find_item_key(contents, block_name)

    if plank_key is not None:
        available_planks += int(contents.get(plank_key, 0))

    if block_key is not None:
        available_blocks += int(contents.get(block_key, 0))

# ==========================================
# CHECK MATERIAL AVAILABILITY
# ==========================================

if available_planks < plank_amount:
    err(
        f"**Not enough {plank_name}!**\n\n"
        f"Requested: {plank_amount:,}\n"
        f"Available: {available_planks:,}"
    )

if available_blocks < block_amount:
    err(
        f"**Not enough {block_name}!**\n\n"
        f"Requested: {block_amount:,}\n"
        f"Available: {available_blocks:,}"
    )

# ==========================================
# CHECK ACTIVITY POINTS
# ==========================================

if not ch.cc_exists("Activity Points"):
    err(
        "You do not have a custom counter named "
        "**Activity Points**."
    )

available_ap = int(ch.get_cc("Activity Points"))

if available_ap < ap_amount:
    err(
        "**Not enough Activity Points!**\n\n"
        f"Requested: {ap_amount:,}\n"
        f"Available: {available_ap:,}"
    )

# ==========================================
# PREPARE INVENTORY DEDUCTIONS
# ==========================================

new_bags = load_json(dump_json(bags))

def remove_material(bag_list, item_name, amount):
    remaining = amount

    for bag in bag_list:
        if remaining <= 0:
            break

        if len(bag) < 2:
            continue

        contents = bag[1]
        item_key = find_item_key(contents, item_name)

        if item_key is None:
            continue

        quantity = int(contents.get(item_key, 0))

        if quantity <= 0:
            continue

        removed = min(quantity, remaining)
        new_quantity = quantity - removed

        if new_quantity > 0:
            contents[item_key] = new_quantity
        else:
            contents.pop(item_key, None)

        remaining -= removed

    return remaining


plank_shortfall = remove_material(
    new_bags, plank_name, plank_amount
)

block_shortfall = remove_material(
    new_bags, block_name, block_amount
)

if plank_shortfall > 0 or block_shortfall > 0:
    err(
        "An inventory validation error occurred. "
        "No contributions were saved."
    )

# ==========================================
# UPDATE PROJECT CONTRIBUTIONS
# ==========================================

new_contributed = {
    "plank": current_planks + plank_amount,
    "block": current_blocks + block_amount,
    "ap": current_ap + ap_amount
}

project["contributed"] = new_contributed

# ==========================================
# RECORD CONTRIBUTOR
# ==========================================

contributor_id = str(ch.owner)

if "contributors" not in project:
    project["contributors"] = {}

if contributor_id not in project["contributors"]:
    project["contributors"][contributor_id] = {
        "character_name": ch.name,
        "plank": 0,
        "block": 0,
        "ap": 0
    }

contributor = project["contributors"][contributor_id]

contributor["character_name"] = ch.name
contributor["plank"] = int(contributor.get("plank", 0)) + plank_amount
contributor["block"] = int(contributor.get("block", 0)) + block_amount
contributor["ap"] = int(contributor.get("ap", 0)) + ap_amount

# ==========================================
# CHECK PROJECT COMPLETION
# ==========================================

project_complete = (
    new_contributed["plank"] >= required_planks
    and new_contributed["block"] >= required_blocks
    and new_contributed["ap"] >= required_ap
)

# ==========================================
# PREPARE COMPLETION UPDATE
# ==========================================

if project_complete:

    prop["building_type"] = project["target"]
    prop["building_size"] = str(
        project.get("target_size", "")
    ).lower()
    prop["category"] = project["category"]
    prop["weekly_upkeep"] = project.get("weekly_upkeep", 0)
    prop["weekly_payout"] = project.get("weekly_payout")

    prop["is_prebuilt"] = False

    if "business" not in prop:
        prop["business"] = {}

    prop["business"]["is_business"] = (
        project["category"] == "Commercial"
    )

    prop["active_project"] = None

# ==========================================
# SAVE CHARACTER AND PROPERTY DATA
# ==========================================

old_ap = available_ap
new_ap = available_ap - ap_amount

try:
    ch.set_cvar("bags", dump_json(new_bags))
    ch.set_cc("Activity Points", new_ap)

    data["properties"][property_id] = prop
    set_gvar(GVAR_ID, dump_json(data))

except:
    # Attempt to restore character resources if saving fails.
    try:
        ch.set_cvar("bags", bags_raw)
        ch.set_cc("Activity Points", old_ap)
    except:
        pass

    err(
        "The contribution could not be fully saved.\n"
        "Please check your inventory, Activity Points, and property ledger "
        "before trying again."
    )

# ==========================================
# CALCULATE PROJECT PROGRESS
# ==========================================

total_required = (
    required_planks + required_blocks + required_ap
)

total_contributed = (
    new_contributed["plank"]
    + new_contributed["block"]
    + new_contributed["ap"]
)

if total_required > 0:
    progress = int((total_contributed / total_required) * 100)
else:
    progress = 100

# ==========================================
# BUILD EMBED
# ==========================================

if project_complete:
    T = "Construction Complete!"

    D = (
        f"**{prop.get('name', 'Property')}** has completed construction!\n\n"
        f"**New Building:** {project['target_name']}\n"
        f"**Category:** {project['category']}\n"
        f"**Property ID:** `{property_id}`"
    )

    F = (
        "New Property Finances|"
        f"**Weekly Upkeep:** {project.get('weekly_upkeep', 0):,} gp\n"
    )

    if project.get("weekly_payout") is not None:
        F += (
            f"**Weekly Payout:** "
            f"{project['weekly_payout']:,} gp"
        )
    else:
        F += "**Weekly Payout:** Not specified"

else:
    T = "Construction Contribution Received"

    D = (
        f"Your contribution has been added to "
        f"**{prop.get('name', 'the property')}**!\n\n"
        f"**Construction Target:** {project['target_name']}\n"
        f"**Property ID:** `{property_id}`\n"
        f"**Overall Progress:** {progress}%"
    )

    F = (
        "Your Contribution|"
        f"**{plank_name}:** {plank_amount:,}\n"
        f"**{block_name}:** {block_amount:,}\n"
        f"**Activity Points:** {ap_amount:,}\n"
        "\n**__Remaining Requirements:__**\n"
        f"**{plank_name}:** {remaining_planks - plank_amount:,}\n"
        f"**{block_name}:** {remaining_blocks - block_amount:,}\n"
        f"**Activity Points:** {remaining_ap - ap_amount:,}\n"
    )

</drac2>
-title "{{T}}"
-desc "{{D}}"
-f "{{F}}"
-color <color>
