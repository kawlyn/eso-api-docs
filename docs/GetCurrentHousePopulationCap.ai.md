+++
title = "GetCurrentHousePopulationCap"
api_version = "101051"
category = "General"
+++

# GetCurrentHousePopulationCap

Returns the maximum number of visitors allowed in the current house.

## Signature

```lua
GetCurrentHousePopulationCap()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| popCap | integer | Returns the maximum number of visitors allowed in the current house. |

## Example

```lua
local maxPopulation = GetCurrentHousePopulationCap()
