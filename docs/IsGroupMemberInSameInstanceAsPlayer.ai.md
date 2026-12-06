+++
title = "IsGroupMemberInSameInstanceAsPlayer"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupMemberInSameInstanceAsPlayer

Checks whether a specified group member is in the same instance as the player.

## Signature

```lua
IsGroupMemberInSameInstanceAsPlayer(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the group member to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInSameInstance | bool | True if the group member is in the same instance, false otherwise. |

## Example

```lua
if not IsGroupMemberInSameInstanceAsPlayer(groupTag) then
    -- Logic for when the group member is in a different instance
end
