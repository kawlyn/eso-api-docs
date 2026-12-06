+++
title = "GetSkillRespecCost"
api_version = "101051"
category = "General"
+++

# GetSkillRespecCost

Returns the integer cost of a skill respec based on the specified allocation mode.

## Signature

```lua
GetSkillRespecCost(*[SkillPointAllocationMode|#SkillPointAllocationMode]* _allocationMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| allocationMode | SkillPointAllocationMode | The mode of skill point allocation to calculate the cost for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The integer cost of the respec. |

## Example

```lua
local allocationMode = SKILLS_AND_ACTION_BAR_MANAGER:GetSkillPointAllocationMode()
local cost = GetSkillRespecCost(allocationMode)
if cost > 0 then
    -- Logic to handle the cost
end
