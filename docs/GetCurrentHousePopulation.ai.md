+++
title = "GetCurrentHousePopulation"
api_version = "101051"
category = "General"
+++

# GetCurrentHousePopulation

Returns the current number of occupants in the player's house.

## Signature

```lua
GetCurrentHousePopulation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| population | integer | Returns the current number of occupants in the player's house. |

## Example

```lua
local currentPopulation = GetCurrentHousePopulation()
print("Current occupants: " .. currentPopulation)
