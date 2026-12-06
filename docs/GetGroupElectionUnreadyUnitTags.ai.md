+++
title = "GetGroupElectionUnreadyUnitTags"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupElectionUnreadyUnitTags

Returns a table of unit tags for players who are not ready in a group election.

## Signature

```lua
GetGroupElectionUnreadyUnitTags()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unreadyPlayers | table | Table of unit tags for players who are not ready in a group election. |

## Example

```lua
local unreadyUnitTags = { GetGroupElectionUnreadyUnitTags() }
local unreadyPlayers = {}
for _, unitTag in pairs(unreadyUnitTags) do
    if IsUnitOnline(unitTag) then
        table.insert(unreadyPlayers, ZO_GetPrimaryPlayerNameFromUnitTag(unitTag))
    end
end
