+++
title = "GetCurrentBackpackUpgrade"
api_version = "101051"
category = "General"
+++

# GetCurrentBackpackUpgrade

Returns the current level of the player's backpack upgrade.

## Signature

```lua
GetCurrentBackpackUpgrade()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentBackpackUpgrade | integer | Returns the current level of the player's backpack upgrade. |

## Example

```lua
local currentUnlock = GetCurrentBackpackUpgrade()
local maxUnlock = GetMaxBackpackUpgrade()
local unlocksRemaining = maxUnlock - currentUnlock
