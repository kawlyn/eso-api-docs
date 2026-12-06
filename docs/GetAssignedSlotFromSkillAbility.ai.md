+++
title = "GetAssignedSlotFromSkillAbility"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetAssignedSlotFromSkillAbility

Returns the index of the action slot assigned to the specified skill ability, or nil if no slot is assigned.

## Signature

```lua
GetAssignedSlotFromSkillAbility(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill (e.g., Weapon, Crafting). |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the specific skill within the line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex:nilable | The index of the assigned action slot, or nil if the skill is not slotted. |

## Example

```lua
local skillType = SKILL_TYPE_WEAPON
local skillLineIndex = 1
local skillIndex = 1
local slotIndex = GetAssignedSlotFromSkillAbility(skillType, skillLineIndex, skillIndex)
if slotIndex then
    print("Slotted at index: " .. slotIndex)
end
