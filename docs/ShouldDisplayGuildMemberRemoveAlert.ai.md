+++
title = "ShouldDisplayGuildMemberRemoveAlert"
api_version = "101051"
category = "Guilds"
+++

# ShouldDisplayGuildMemberRemoveAlert

Determines whether to display an alert when a guild member is removed.

## Signature

```lua
ShouldDisplayGuildMemberRemoveAlert(string characterName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The name of the character who was removed from the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldDisplay | bool | True if an alert should be displayed, false otherwise. |

## Example

```lua
if ShouldDisplayGuildMemberRemoveAlert("TestCharacter") then
    print("Alert should be shown")
end
