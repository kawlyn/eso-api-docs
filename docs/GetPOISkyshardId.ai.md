+++
title = "GetPOISkyshardId"
api_version = "101051"
category = "General"
+++

# GetPOISkyshardId

Retrieves the ID of a skyshard located at a specific zone and point of interest index.

## Signature

```lua
GetPOISkyshardId(luaindex zoneIndex, luaindex poiIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the point of interest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skyshardId | integer | The ID of the skyshard, or 0 if no skyshard is found. |

## Example

```lua
local skyshardId = GetPOISkyshardId(zoneIndex, poiIndex)
if skyshardId ~= 0 then
    local hintText = GetSkyshardHint(skyshardId)
end
