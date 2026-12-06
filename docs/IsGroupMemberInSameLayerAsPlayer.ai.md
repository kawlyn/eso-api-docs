+++
title = "IsGroupMemberInSameLayerAsPlayer"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupMemberInSameLayerAsPlayer

Checks whether a specific group member is in the same layer as the player.

## Signature

```lua
IsGroupMemberInSameLayerAsPlayer(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the group member to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInSameLayer | bool | True if the group member is in the same layer as the player, otherwise false. |

## Example

```lua
local groupTag = "group1"
if not IsGroupMemberInSameLayerAsPlayer(groupTag) then
    print("Group member is in a different layer.")
end
