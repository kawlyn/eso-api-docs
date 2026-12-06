+++
title = "GetUnitZoneIndex"
api_version = "101051"
category = "General"
+++

# GetUnitZoneIndex

Returns the index of the zone for a specified unit.

## Signature

```lua
GetUnitZoneIndex(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex:nilable | The index of the zone for the specified unit. |

## Example

```lua
local zoneIndex = GetUnitZoneIndex("player")
