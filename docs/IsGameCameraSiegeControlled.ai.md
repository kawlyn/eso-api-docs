+++
title = "IsGameCameraSiegeControlled"
api_version = "101051"
category = "General"
+++

# IsGameCameraSiegeControlled

Checks if the game camera is currently controlling a siege engine.

## Signature

```lua
IsGameCameraSiegeControlled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | Returns true if the game camera is currently controlling a siege engine. |

## Example

```lua
siegeHealthAttributeBar:SetExternalVisibilityRequirement(function()
    return IsGameCameraSiegeControlled() or IsPlayerEscortingRam()
end)
