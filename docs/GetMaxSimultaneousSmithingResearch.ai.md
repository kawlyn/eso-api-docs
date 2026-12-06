+++
title = "GetMaxSimultaneousSmithingResearch"
api_version = "101051"
category = "General"
+++

# GetMaxSimultaneousSmithingResearch

Returns the maximum number of research projects that can be active simultaneously for a specific crafting skill type.

## Signature

```lua
GetMaxSimultaneousSmithingResearch(craftingSkillType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | TradeskillType | The specific crafting skill type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxSimultaneousResearch | integer | The maximum number of research projects allowed to be active simultaneously for the specified crafting skill type. |

## Example

```lua
local craftingType = SMI_SMITHING
local maxResearchable = GetMaxSimultaneousSmithingResearch(craftingType)
if numCurrentlyResearching >= maxResearchable then
    print("At max research limit")
end
