+++
title = "GetCurrentSubZonePOIIndices"
api_version = "101051"
category = "General"
+++

# GetCurrentSubZonePOIIndices

Gets the indices of the current sub-zone point of interest.

## Signature

```lua
GetCurrentSubZonePOIIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneIndex | luaindex:nilable | The index of the current sub-zone. |
| poiIndex | luaindex:nilable | The index of the current point of interest. |

## Example

```lua
local zoneIndex, poiIndex = GetCurrentSubZonePOIIndices()
