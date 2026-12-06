+++
title = "GetDigSpotStability"
api_version = "101051"
category = "General"
+++

# GetDigSpotStability

Returns the current and maximum stability values for the current dig spot.

## Signature

```lua
GetDigSpotStability()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| current | integer | The current stability value. |
| max | integer | The maximum stability value. |

## Example

```lua
local currentStability, maxStability = GetDigSpotStability()
local halfCurrentStability, halfMaxStability = currentStability * 0.5, maxStability * 0.5
self.stabilityBarLeft:SetMinMax(0, halfMaxStability)
self.stabilityBarLeft:SetValue(halfCurrentStability)
