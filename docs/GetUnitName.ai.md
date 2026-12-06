+++
title = "GetUnitName"
api_version = "101051"
category = "General"
+++

# GetUnitName

Returns the name of the unit associated with the specified unit tag.

## Signature

```lua
GetUnitName(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag identifying the unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the unit. |

## Example

```lua
local playerName = GetUnitName("player")
