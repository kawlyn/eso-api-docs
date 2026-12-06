+++
title = "GetMapLocationIcon"
api_version = "101051"
category = "General"
+++

# GetMapLocationIcon

Returns the icon texture, normalized coordinates, and radius for a specific map location index.

## Signature

```lua
GetMapLocationIcon(locationIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| locationIndex | luaindex | The index of the map location. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | string | The icon texture name. |
| normalizedX | number | The normalized X coordinate. |
| normalizedZ | number | The normalized Z coordinate. |
| normalizedRadius | number | The normalized radius of the pin. |

## Example

```lua
local icon, normalizedX, normalizedZ, normalizedRadius = GetMapLocationIcon(locationIndex)
if icon ~= "" then
    -- Create a pin using the retrieved values
end
