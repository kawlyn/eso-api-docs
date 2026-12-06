+++
title = "GetNumFriends"
api_version = "101051"
category = "General"
+++

# GetNumFriends

Returns the total number of friends in the player's friends list.

## Signature

```lua
GetNumFriends()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFriends | integer | The total number of friends in the player's friends list. |

## Example

```lua
for i = 1, GetNumFriends() do
    local displayName, _, playerStatus = GetFriendInfo(i)
    if not onlineOnly or playerStatus ~= PLAYER_STATUS_OFFLINE then
        ZO_AutoComplete.IncludeOrExcludeResult(results, ZO_FormatUserFacingDisplayName(displayName), include)
    end
end
