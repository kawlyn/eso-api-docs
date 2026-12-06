+++
title = "IsGroupMemberInRemoteRegion"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupMemberInRemoteRegion

Checks if a specified group member is in a different region than the player.

## Signature

```lua
IsGroupMemberInRemoteRegion(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the group member to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inRemoteRegion | bool | True if the group member is in a different region, false otherwise. |

## Example

```lua
local groupLeaderUnitTag = "player1"
if IsGroupMemberInRemoteRegion(groupLeaderUnitTag) then
    print("Group leader is in a different region")
end
