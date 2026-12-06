+++
title = "IsUnitFriendlyFollower"
api_version = "101051"
category = "General"
+++

# IsUnitFriendlyFollower

Checks whether the specified unit is a friendly follower.

## Signature

```lua
IsUnitFriendlyFollower(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isFollowing | bool | `true` if the unit is a friendly follower, `false` otherwise. |

## Example

```lua
if IsUnitFriendlyFollower("reticleover") then
    -- Handle friendly follower logic
end
