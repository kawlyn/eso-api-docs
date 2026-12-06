+++
title = "CanJumpToHouseFromCurrentLocation"
api_version = "101051"
category = "Group & Instance"
+++

# CanJumpToHouseFromCurrentLocation

Checks if the player is currently in a location where they can teleport to a house.

## Signature

```lua
CanJumpToHouseFromCurrentLocation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canJumpToHouseFromCurrentLocation | bool | True if the player can teleport to a house from their current location, otherwise false. |

## Example

```lua
local canJumpToHouse = CanJumpToHouseFromCurrentLocation()
