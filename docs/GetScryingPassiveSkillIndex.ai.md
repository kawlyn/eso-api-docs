+++
title = "GetScryingPassiveSkillIndex"
api_version = "101051"
category = "General"
+++

# GetScryingPassiveSkillIndex

Returns the index of a specific scrying passive skill.

## Signature

```lua
GetScryingPassiveSkillIndex([ScryingPassiveSkill|#ScryingPassiveSkill] scryingPassiveSkill)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| scryingPassiveSkill | ScryingPassiveSkill | The specific scrying passive skill to get the index for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scryingPassiveSkillIndex | luaindex | The index of the provided scrying passive skill. |

## Example

```lua
local scryingPassiveSkillIndex = GetScryingPassiveSkillIndex(SCRYING_PASSIVE_SKILL_ANTIQUARIAN_INSIGHT)
