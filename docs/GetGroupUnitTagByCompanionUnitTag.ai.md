+++
title = "GetGroupUnitTagByCompanionUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupUnitTagByCompanionUnitTag

Returns the unit tag of the group member associated with the provided companion unit tag.

## Signature

```lua
GetGroupUnitTagByCompanionUnitTag(string companionUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionUnitTag | string | The unit tag of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| groupUnitTag | string:nilable | The unit tag of the group member associated with the companion, or nil if no group member is found. |

## Example

```lua
local companionTag = "companion_123"
local groupTag = GetGroupUnitTagByCompanionUnitTag(companionTag)

if groupTag then
    ReportUnitChanged(groupTag)
end
