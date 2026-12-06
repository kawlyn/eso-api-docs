+++
title = "GetNumMaps"
api_version = "101051"
category = "General"
+++

# GetNumMaps

Returns the total number of maps available in the game.

## Signature

```lua
GetNumMaps()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMaps | integer | Returns the total number of maps. |

## Example

```lua
for i = 1, GetNumMaps() do
    local mapName, mapType, mapContentType, zoneIndex, description = GetMapInfoByIndex(i)
end
