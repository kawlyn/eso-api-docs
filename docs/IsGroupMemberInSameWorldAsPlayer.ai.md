+++
title = "IsGroupMemberInSameWorldAsPlayer"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupMemberInSameWorldAsPlayer

Checks whether a specified group member is in the same world as the player.

## Signature

```lua
IsGroupMemberInSameWorldAsPlayer(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the group member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInSameWorld | bool | True if the group member is in the same world as the player, false otherwise. |

## Example

```lua
local groupTag = "group1"
if IsGroupMemberInSameWorldAsPlayer(groupTag) then
    -- Logic for same world
end
