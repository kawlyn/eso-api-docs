+++
title = "IsFriend"
api_version = "101051"
category = "General"
+++

# IsFriend

Determines if a specified character or display name is a friend.

## Signature

```lua
IsFriend(string charOrDisplayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| charOrDisplayName | string | The character or display name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFriend | bool | True if the target is a friend, false otherwise. |

## Example

```lua
local playerName = "PlayerName"
if not IsFriend(playerName) then
    print("Player is not a friend")
end
