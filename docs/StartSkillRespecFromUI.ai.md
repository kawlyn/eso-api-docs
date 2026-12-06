+++
title = "StartSkillRespecFromUI"
api_version = "101051"
category = "General"
+++

# StartSkillRespecFromUI

Initiates the skill respec interaction from the user interface.

## Signature

```lua
StartSkillRespecFromUI()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if GetInteractionType() == INTERACTION_SKILL_RESPEC then
    SKILLS_AND_ACTION_BAR_MANAGER:SetSkillPointAllocationMode(SKILL_POINT_ALLOCATION_MODE_FULL)
else
    StartSkillRespecFromUI()
end
