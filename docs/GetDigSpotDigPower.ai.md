+++
title = "GetDigSpotDigPower"
api_version = "101051"
category = "General"
+++

# GetDigSpotDigPower

Returns the current and maximum dig power of the current dig spot.

## Signature

```lua
GetDigSpotDigPower()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| current | integer | The current dig power of the spot. |
| max | integer | The maximum dig power of the spot. |

## Example

```lua
local current, max = GetDigSpotDigPower()
