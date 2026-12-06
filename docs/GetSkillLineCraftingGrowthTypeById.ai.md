+++
title = "GetSkillLineCraftingGrowthTypeById"
api_version = "101051"
category = "General"
+++

# GetSkillLineCraftingGrowthTypeById

Returns the crafting growth type for a specific skill line ID.

## Signature

```lua
GetSkillLineCraftingGrowthTypeById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftingSkillType | TradeskillType | The crafting growth type associated with the skill line. |

## Example

```lua
local growthType = GetSkillLineCraftingGrowthTypeById(skillLineId)
