+++
title = "StowAllVirtualItems"
api_version = "101051"
category = "General"
+++

# StowAllVirtualItems

Stows all virtual items, such as gemmable materials, in the player's inventory.

## Signature

```lua
StowAllVirtualItems()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if hadGemmableMaterial then
    ZO_Dialogs_ShowPlatformDialog("CONFIRM_STOW_ALL_GEMIFIABLE")
else
    StowAllVirtualItems()
end
