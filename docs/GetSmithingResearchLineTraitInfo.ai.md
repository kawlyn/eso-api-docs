+++
title = "GetSmithingResearchLineTraitInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingResearchLineTraitInfo

Returns information about a specific trait within a smithing research line.

## Signature

```lua
GetSmithingResearchLineTraitInfo(*[TradeskillType|#TradeskillType]* _craftingSkillType_, *luaindex* _researchLineIndex_, *luaindex* _traitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | [TradeskillType|#TradeskillType] | The crafting type for the research line. |
| researchLineIndex | luaindex | The index of the research line. |
| traitIndex | luaindex | The index of the trait within the research line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| traitType | [ItemTraitType|#ItemTraitType] | The type of the trait. |
| traitDescription | string | The description of the trait. |
| known | bool | True if the player knows this trait; otherwise, false. |

## Example

```lua
local craftingType = CRAFTING_TYPE_BLACKSMITHING
local researchLineIndex = 1
local traitIndex = 1

local traitType, traitDescription, known = GetSmithingResearchLineTraitInfo(craftingType, researchLineIndex, traitIndex)

if known then
    print("Trait is known: " .. traitDescription)
end
