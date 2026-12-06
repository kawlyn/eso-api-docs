+++
title = "IsPlayerInGroup"
api_version = "101051"
category = "Group & Instance"
+++

# IsPlayerInGroup

Determines whether the specified player is in the player's group.

## Signature

```lua
IsPlayerInGroup(string characterOrDisplayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The name of the character or display name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inGroup | bool | True if the specified player is in the player's group, false otherwise. |

## Example

```lua
local characterName = "PlayerName"
if IsPlayerInGroup(characterName) then
    print("Player is in group")
end
