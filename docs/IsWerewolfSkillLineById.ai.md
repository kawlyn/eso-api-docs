+++
title = "IsWerewolfSkillLineById"
api_version = "101051"
category = "General"
+++

# IsWerewolfSkillLineById

Checks if the provided skill line ID corresponds to the Werewolf skill line.

## Signature

```lua
IsWerewolfSkillLineById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isWerewolfSkillLine | bool | True if the skill line is the Werewolf skill line, otherwise false. |

## Example

```lua
local isWerewolf = IsWerewolfSkillLineById(12345)
