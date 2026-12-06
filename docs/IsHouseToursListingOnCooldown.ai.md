+++
title = "IsHouseToursListingOnCooldown"
api_version = "101051"
category = "General"
+++

# IsHouseToursListingOnCooldown

Checks if the house tours listing operation is currently on cooldown.

## Signature

```lua
IsHouseToursListingOnCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOnCooldown | bool | True if the listing operation is on cooldown, false otherwise. |

## Example

```lua
local isListingOnCooldown = IsHouseToursListingOnCooldown()
