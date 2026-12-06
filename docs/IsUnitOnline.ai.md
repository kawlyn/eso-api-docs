+++
title = "IsUnitOnline"
api_version = "101051"
category = "General"
+++

# IsUnitOnline

Checks whether the specified unit is currently online.

## Signature

```lua
IsUnitOnline(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOnline | bool | True if the unit is online, false otherwise. |

## Example

```lua
local function IsAnyGroupMemberOffline()
    for i = 1, MAX_GROUP_SIZE_THRESHOLD do
        local unitTag = ZO_Group_GetUnitTagForGroupIndex(i)
        if not IsUnitOnline(unitTag) then
            return true
        end
    end
end
