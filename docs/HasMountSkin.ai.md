+++
title = "HasMountSkin"
api_version = "101051"
category = "General"
+++

# HasMountSkin

Checks if the player has a mount skin equipped.

## Signature

```lua
HasMountSkin()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | bool | True if the player has a mount skin, false otherwise. |

## Example

```lua
local initialFragment = HasMountSkin() and SI_STABLE_STABLES_TAB or SI_STORE_MODE_BUY
