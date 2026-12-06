+++
title = "IsGuildMate"
api_version = "101051"
category = "Guilds"
+++

# IsGuildMate

Checks if the specified character or display name is a member of the player's guild.

## Signature

```lua
IsGuildMate(string charOrDisplayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| charOrDisplayName | string | The character or display name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGuildMate | bool | True if the character is a guild mate, otherwise false. |

## Example

```lua
local isGuildMate = IsGuildMate("PlayerName")
if isGuildMate then
    print("The player is a guild mate.")
end
