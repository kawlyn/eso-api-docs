+++
title = "GetFriendInfo"
api_version = "101051"
category = "General"
+++

# GetFriendInfo

Retrieves information about a friend in the player's friends list.

## Signature

```lua
GetFriendInfo(friendIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| friendIndex | luaindex | The index of the friend in the player's friends list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the friend. |
| note | string | The note associated with the friend. |
| playerStatus | [PlayerStatus|#PlayerStatus] | The online status of the friend. |
| secsSinceLogoff | integer | The number of seconds since the friend logged off. |

## Example

```lua
local numFriends = GetNumFriends()
for i = 1, numFriends do
    local displayName, note, playerStatus, secsSinceLogoff = GetFriendInfo(i)
    if playerStatus ~= PLAYER_STATUS_OFFLINE then
        print(displayName .. " is online.")
    end
end
