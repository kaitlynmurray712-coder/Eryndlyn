embed
<drac2>
# ==========================================
# PROPERTY COMMAND HELP
# ==========================================

T = "Property Management : Help"

D = (
    "Manage land, buildings, and construction projects "
    "through the shared property ledger.\n\n"
    "**Available Commands:**\n"
    "`!property buy` : Purchase land or a prebuilt property.\n"
    "`!property upgrade` : Start a construction project.\n"
    "`!property contribute` : Contribute materials and Activity Points.\n"
    "`!property status` : View property and construction details.\n\n"
    
    "**Buying Land:**\n"
    "`!property buy land <size> <name>`\n\n"
    "**Available Sizes:** Small, Medium, Large\n\n"
    "**Land Prices:**\n"
    "Small: 1,500 gp\n"
    "Medium: 3,000 gp\n"
    "Large: 7,000 gp\n\n"

    "**Buying a Prebuilt Property:**\n"
    "`!property buy property <type> <name>`\n\n"
    "**Residential:**\n"
    "condo : 2,500 gp\n"
    "townhouse : 5,500 gp\n"
    "large-house : 9,500 gp\n"
    "mansion : 15,000 gp\n\n"
    "**Commercial:**\n"
    "small-cart : 2,500 gp\n"
    "medium-business : 5,000 gp\n"
    "large-business : 10,000 gp\n"
    "warehouse : 20,000 gp\n\n"
    "**Religious:**\n"
    "altar : 2,500 gp\n"
    "chapel : 5,000 gp\n"
    "temple : 10,000 gp\n"
    "cathedral : 20,000 gp\n\n"

    "**Starting Construction:\n**"
    "`!property upgrade <property_id>`\n\n"
    "For vacant land, specify a construction path:\n"
    "`!property upgrade <property_id> commercial`\n"
    "`!property upgrade <property_id> religious`\n"
    "`!property upgrade <property_id> residential`\n"
    "`!property upgrade <property_id> refinery`\n\n"
    "Existing buildings automatically start their next upgrade.\n"
    "Land must meet the required size for the target building.\n\n"

    "**Contributing to Construction:**\n"
    "`!property contribute <property_id> <planks> <blocks> <AP>`\n\n"
    "**Example:**\n"
    "`!property contribute property_1 100 500 16`\n\n"
    "Contribute the required plank type, block type, and Activity Points.\n"
    "Material rarity depends on the construction project.\n"
    "Contributions are shared between all characters.\n\n"

    "**Viewing Property Status:\n**"
    "`!property status <property_id>`\n\n"
    "View property ownership, building details, weekly finances, "
    "construction progress, remaining requirements, and contributors."
)

</drac2>
-title "{{T}}"
-desc "{{D}}"
-color <color>
