+++
title = "GetImperialCityMapIndex"
api_version = "101051"
category = "General"
+++

# GetImperialCityMapIndex

Returns the map index for the Imperial City.

## Signature

```lua
GetImperialCityMapIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex:nilable | The map index for the Imperial City. |

## Example

```lua
local imperialCityIndex = GetImperialCityMapIndex()
if imperialCityIndex == GetCurrentMapIndex() then
    -- Logic to handle Imperial City map
end
