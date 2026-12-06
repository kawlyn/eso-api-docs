+++
title = "GetDigSpotMinPowerPerSpender"
api_version = "101051"
category = "General"
+++

# GetDigSpotMinPowerPerSpender

Returns the minimum power required per spender for the current dig spot.

## Signature

```lua
GetDigSpotMinPowerPerSpender()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minPower | integer | The minimum power required per spender for the current dig spot. |

## Example

```lua
local minSpendablePower = GetDigSpotMinPowerPerSpender()
