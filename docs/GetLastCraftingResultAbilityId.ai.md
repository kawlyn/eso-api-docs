+++
title = "GetLastCraftingResultAbilityId"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultAbilityId

Returns the ability ID associated with the most recent crafting result.

## Signature

```lua
GetLastCraftingResultAbilityId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | Returns the ability ID of the item created in the last crafting attempt. |

## Example

```lua
local abilityId = GetLastCraftingResultAbilityId()
local playerSkillProgressionData = SKILLS_DATA_MANAGER:GetProgressionDataByAbilityId(abilityId)
