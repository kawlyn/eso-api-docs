+++
title = "GetCollectibleCooldownAndDuration"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCooldownAndDuration

Returns the remaining cooldown time and the total cooldown duration for a specific collectible.

## Signature

```lua
GetCollectibleCooldownAndDuration(collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownRemaining | integer | The remaining time in milliseconds before the cooldown ends. |
| cooldownDuration | integer | The total cooldown duration in milliseconds. |

## Example

```lua
local remaining, duration = GetCollectibleCooldownAndDuration(collectibleId)
UpdateCooldown(inventorySlot, remaining, duration)
