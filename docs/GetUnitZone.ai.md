+++
title = "GetUnitZone"
api_version = "101051"
category = "General"
+++

# GetUnitZone

Returns the name of the zone the specified unit is currently in.

## Signature

```lua
GetUnitZone(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneName | string | The name of the zone the unit is currently in. |

## Example

```lua
local zoneName = GetUnitZone("player")
