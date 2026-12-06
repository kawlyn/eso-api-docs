+++
title = "GetNumPOIs"
api_version = "101051"
category = "General"
+++

# GetNumPOIs

Returns the number of Points of Interest (POIs) for a specific zone index.

## Signature

```lua
GetNumPOIs(*luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPOIs | integer | The number of POIs in the specified zone. |

## Example

```lua
local zoneIndex = GetCurrentMapZoneIndex()
for i = 1, GetNumPOIs(zoneIndex) do
    CreateSinglePOIPin(zoneIndex, i)
end
