+++
title = "GetCompanionSkillLineId"
api_version = "101051"
category = "General"
+++

# GetCompanionSkillLineId

Returns the unique ID of a companion skill line based on the provided skill type and index.

## Signature

```lua
GetCompanionSkillLineId(*[SkillType|#SkillType]* _skillType_, *luaindex* _skillLineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillType | [SkillType|#SkillType] | The type of companion skill. |
| skillLineIndex | luaindex | The index of the specific skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The unique ID of the companion skill line. |

## Example

```lua
local id = GetCompanionSkillLineId(SKILL_TYPE_COMBAT, 1)
