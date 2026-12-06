+++
title = "GetFirstFreeValidSlotForSkillAbility"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetFirstFreeValidSlotForSkillAbility

Returns the index of the first free slot on the action bar that can accommodate the specified skill ability.

## Signature

```lua
GetFirstFreeValidSlotForSkillAbility(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of skill to check for a free slot. |
| skillLineIndex | luaindex | The index of the skill line. |
| skillIndex | luaindex | The index of the specific skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| freeSlotIndex | luaindex:nilable | The index of the first free valid slot, or nil if no slot is found. |

## Example

No examples found in call sites.
