+++
title = "GetSavedDyeSetDyes"
api_version = "101051"
category = "General"
+++

# GetSavedDyeSetDyes

Retrieves the dye IDs for a specific saved dye set.

## Signature

```lua
GetSavedDyeSetDyes(*luaindex* _dyeSetIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeSetIndex | luaindex | The index of the saved dye set to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryDyeId | integer | The dye ID for the primary channel. |
| secondaryDyeId | integer | The dye ID for the secondary channel. |
| accentDyeId | integer | The dye ID for the accent channel. |

## Example

```lua
local primaryDyeId, secondaryDyeId, accentDyeId = GetSavedDyeSetDyes(1)
local dyeId = select(2, GetSavedDyeSetDyes(1))
