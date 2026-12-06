+++
title = "GetMapCustomMaxZoom"
api_version = "101051"
category = "General"
+++

# GetMapCustomMaxZoom

Retrieves the custom maximum zoom level for the map.

## Signature

```lua
GetMapCustomMaxZoom()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| customMaxZoom | number:nilable | Retrieves the custom maximum zoom level for the map. |

## Example

```lua
local customMaxZoom = GetMapCustomMaxZoom()
if customMaxZoom then
    return customMaxZoom
end
