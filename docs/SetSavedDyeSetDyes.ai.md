+++
title = "SetSavedDyeSetDyes"
api_version = "101051"
category = "General"
+++

# SetSavedDyeSetDyes

Updates the primary, secondary, and accent dyes for a specific saved dye set index.

## Signature

```lua
SetSavedDyeSetDyes(luaindex dyeSetIndex, integer primaryDyeId, integer secondaryDyeId, integer accentDyeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeSetIndex | luaindex | The index of the saved dye set to update. |
| primaryDyeId | integer | The ID of the dye to apply to the primary slot. |
| secondaryDyeId | integer | The ID of the dye to apply to the secondary slot. |
| accentDyeId | integer | The ID of the dye to apply to the accent slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local dyeSetIndex = 1
local primaryDyeId = 12345
local secondaryDyeId = 67890
local accentDyeId = 11111

SetSavedDyeSetDyes(dyeSetIndex, primaryDyeId, secondaryDyeId, accentDyeId)
