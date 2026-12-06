+++
title = "GetDigSpotDurability"
api_version = "101051"
category = "General"
+++

# GetDigSpotDurability

Returns the current and maximum durability of the dig spot.

## Signature

```lua
GetDigSpotDurability()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| current | integer | The current durability of the dig spot. |
| max | integer | The maximum durability of the dig spot. |

## Example

```lua
local current, max = GetDigSpotDurability()
