+++
title = "GetGroupIndexByUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupIndexByUnitTag

Returns the group index associated with the specified unit tag.

## Signature

```lua
GetGroupIndexByUnitTag(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sortIndex | luaindex | The group index of the unit. |

## Example

```lua
local groupIndex = GetGroupIndexByUnitTag("player")
