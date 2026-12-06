+++
title = "GetNumSkyshardsInZone"
api_version = "101051"
category = "General"
+++

# GetNumSkyshardsInZone

Returns the number of skyshards located in the specified zone.

## Signature

```lua
GetNumSkyshardsInZone(*integer* _zoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneId | integer | The ID of the zone to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkyshards | integer | The number of skyshards in the zone. |

## Example

```lua
local zoneId = 1
local numSkyshardsInZone = GetNumSkyshardsInZone(zoneId)
for skyshardIndex = 1, numSkyshardsInZone do
    print("Skyshard index: " .. skyshardIndex)
end
