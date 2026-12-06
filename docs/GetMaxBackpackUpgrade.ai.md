+++
title = "GetMaxBackpackUpgrade"
api_version = "101051"
category = "General"
+++

# GetMaxBackpackUpgrade

Returns the maximum upgrade level for the player's backpack.

## Signature

```lua
GetMaxBackpackUpgrade()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxBackpackUpgrade | integer | The maximum upgrade level for the player's backpack. |

## Example

```lua
local currentUnlock = GetCurrentBackpackUpgrade()
local maxUnlock = GetMaxBackpackUpgrade()
self.bagUpgradeButton:SetHidden(currentUnlock >= maxUnlock)
