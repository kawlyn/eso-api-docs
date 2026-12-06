+++
title = "GetMapType"
api_version = "101051"
category = "General"
+++

# GetMapType

Returns the type of the current map.

## Signature

```lua
GetMapType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapType | UIMapType | The type of the current map. |

## Example

```lua
if GetMapType() == MAPTYPE_COSMIC then
    -- Logic for cosmic map
end
