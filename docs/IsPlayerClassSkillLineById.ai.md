+++
title = "IsPlayerClassSkillLineById"
api_version = "101051"
category = "General"
+++

# IsPlayerClassSkillLineById

Checks if the specified skill line belongs to the player's class.

## Signature

```lua
IsPlayerClassSkillLineById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlayerClassSkillLine | bool | True if the skill line belongs to the player's class, otherwise false. |

## Example

```lua
local isClassSkill = IsPlayerClassSkillLineById(12345)
