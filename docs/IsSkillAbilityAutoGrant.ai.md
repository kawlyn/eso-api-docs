+++
title = "IsSkillAbilityAutoGrant"
api_version = "101051"
category = "General"
+++

# IsSkillAbilityAutoGrant

Checks if a specific skill ability is automatically granted to the player.

## Signature

```lua
IsSkillAbilityAutoGrant(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_, *luaindex* _skillIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | None |
| skillLineIndex | luaindex | None |
| skillIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAutoGrant | bool | None |

## Example

```lua
local skillType, skillLineIndex = self.skillLineData:GetIndices()
local skillIndex = self:GetIndex()
local isAutoGrant = IsSkillAbilityAutoGrant(skillType, skillLineIndex, skillIndex)
